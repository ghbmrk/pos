"""Hiltless as a recovery-throughput engine: which pool pays the 8% and how fast it refills (docs/build-hiltless-best.md).

Time-step sim of one single-target fight under the owner's 2026-12-04 assumptions: a support lets any skill consume
Blood-Soaked; Blood Loss on the player works like bleeding (each payment lasts 5 s, mode "window"; or the total holds
while paying, mode "refresh"); additive cloning (1 + 0.5 x afterimages + 0.5 x Shades).

First principles (see the doc): with every hit a paid attack, Blood Loss B = 5 s x pay rate, and the pay rate is capped
by recovery R (resource per second). Uses per second = R / (0.08 x life x copies). So
    DPS ~ 0.6 x copies x B x uses/s x hits per use = 3 x R x copies x uses/s x hits per use (x skill multipliers)
and, when R is a fixed fraction r of life, DPS ~ 37.5 x r^2 x life x hits per use. Recovery throughput is the scalar.

Sourced (poe2db, fetched 2026-12-04):
- Leech keyword: "Leech recovers an amount of Life, Mana, Energy Shield, or Rage over one second ... Only one instance
  of Leech for each resource can provide recovery at a time."  Vaal Pact: "Leech Life 67% less quickly".
- Energy Shield Recharge keyword: "Lost Energy Shield will start Recharging at a rate of 12.5% per second after a base
  delay of 4 seconds. Further loss of Energy Shield resets this delay, interrupting Recharge."
- Life Recharge keyword (Eternal Youth / Tetzlapokal's Desire): same 12.5%/s, 4 s, "Modifiers to Energy Shield Recharge
  Rate or to how fast it starts will also apply to Life Recharge."
- Prayers for Rain (Keth Raiment body armour): "30% slower start of Energy Shield Recharge", "Energy Shield Recharge is
  not interrupted by Damage if Recharge began Recently" (Recently = past 4 seconds).
- Essentia Sanguis (Furtive Wraps gloves): "Life Leech is Converted to Energy Shield Leech".
- Recoup keyword: "When you take damage from a Hit ..." (self-damage is not a Hit, so recoup is not modelled).
- PoB-PoE2 dev Data/Misc.lua: BaseBleedingDuration = 5.
Assumed (switches): leech instances are at their cap (hits are huge); instance cap 10% of the pool (PoB
MaxLifeLeechInstance); Hiltless self-damage is taken from Energy Shield first and still counts as Blood Loss; spells
triggered without an attack use pay nothing.

Run: python -m pos_pipeline.sim_hiltless_pool
"""
from __future__ import annotations

from dataclasses import dataclass, replace

DT = 0.01
HILTLESS_HIT = (60 + 109) / 2 * 1.99
HILTLESS_APS = 1.46 * 1.12
COST = 0.08
ADDED_PER_BL = 0.6
RARE_HIT, RARE_APS = 370.0, 1.6      # GUESS: good rare 2H sword local average hit
ECHO_CD, ECHO_CAST = 12.8, 0.8


@dataclass(frozen=True)
class Build:
    life: float = 5_000.0
    es: float = 0.0                  # energy shield; Hiltless damage is taken from it first
    copies: int = 1                  # 2 = two Hiltless (Giant's Blood)
    inc_as: float = 0.5
    skill_pct: float = 150.0
    hits_per_use: float = 1.0        # free hits on the target per paid use (multi-hit, Shades at 0.5 each)
    afterimages: int = 0             # Echoing Strikes, 0.5 each on the empowered strike
    spell_hits_s: float = 0.0        # triggered consumer spell hits per second, paying nothing (weight 1, no base)
    leech: str = "keyword"           # "keyword": one instance at a time over 1 s; "pob": 2%/s instances, 20%/s cap
    vaal_pact: bool = False          # leech 67% less quickly, no other life recovery
    es_leech: bool = False           # Essentia Sanguis: life leech becomes ES leech (cap is 10% of ES)
    recharge: str = "none"           # "none", "es" (Prayers for Rain no-interrupt), "es_plain", "life" (Eternal Youth)
    inc_recharge: float = 1.0        # increased recharge rate
    faster_start: float = 1.0        # faster start of recharge (Prayers for Rain's 30% slower is folded in)
    regen: float = 0.01              # life regenerated per second, fraction of life (GUESS: small tree/gear regen)
    pause_below: float = 0.10        # stop attacking when the paying pool falls below this, until recharge runs
    floor: float = 0.30              # never pay below this fraction of life
    mode: str = "window"             # "window" or "refresh"
    duration: float = 5.0
    fight: float = 30.0
    weapon: str = "hiltless"


def run(b: Build) -> dict:
    hil = b.weapon == "hiltless"
    base = HILTLESS_HIT if hil else RARE_HIT
    aps = (HILTLESS_APS if hil else RARE_APS) * (1 + b.inc_as)
    L, E = b.life, b.es
    life, es, t = L, E, 0.0
    pays: list[tuple[float, float]] = []
    bl = 0.0
    last_pay, last_loss_es, last_loss_life = -1e9, -1e9, -1e9
    es_rch_start = life_rch_start = None
    leech_until = -1.0
    next_attack, echo_ready, empowered, busy_until = 0.0, 0.0, False, -1.0
    paused = False
    dmg = uses = paid = 0.0
    bl_sum = 0.0
    min_life = 1.0
    delay = 4.0 / (1 + b.faster_start)
    rch_rate = 0.125 * (1 + b.inc_recharge)
    if b.leech == "keyword":
        leech_rate = 0.10 / (3.0 if b.vaal_pact else 1.0)
    else:
        leech_rate = 0.20
    while t < b.fight:
        # recharge state
        if b.recharge in ("es", "es_plain") and E > 0:
            if es < E and es_rch_start is None and t - last_loss_es >= delay:
                es_rch_start = t
        if b.recharge == "life" and life < L and life_rch_start is None and t - last_loss_life >= delay:
            life_rch_start = t
        if paused:
            on_es = E > 0 and b.recharge != "life"
            recent = es_rch_start is not None and t - es_rch_start < 4.0
            if (b.recharge == "es" and recent) or (es >= 0.95 * E if on_es else life >= 0.95 * L):
                paused = False
        # Echoing Strikes: cast while not taking damage
        if b.afterimages and t >= echo_ready and not empowered and t >= busy_until:
            busy_until, empowered, echo_ready = t + ECHO_CAST, True, t + ECHO_CAST + ECHO_CD
        cost = COST * b.copies * L if hil else 0.0
        can_pay = life + es - cost >= b.floor * L
        if hil and b.recharge != "none" and not paused:
            on_es = E > 0 and b.recharge != "life"
            level = es / E if on_es else life / L
            recent = b.recharge == "es" and es_rch_start is not None and t - es_rch_start < 4.0
            if level < b.pause_below and not recent:
                paused = True
        if t >= busy_until and t >= next_attack and not paused and can_pay:
            if hil:
                take_es = min(es, cost)
                es -= take_es
                life -= cost - take_es
                if take_es > 0:
                    last_loss_es = t
                    if not (b.recharge == "es" and es_rch_start is not None and t - es_rch_start < 4.0):
                        es_rch_start = None
                if cost - take_es > 0:
                    last_loss_life = t
                    life_rch_start = None
                pays.append((t, cost))
                bl += cost
                last_pay = t
                paid += cost
                leech_until = t + (3.0 if b.vaal_pact else 1.0) if b.leech == "keyword" else t + 5.0
            w = b.hits_per_use
            if empowered:
                w += 0.5 * b.afterimages
                empowered = False
            added = ADDED_PER_BL * b.copies * bl if hil else 0.0
            dmg += (base + added) * b.skill_pct / 100 * w
            uses += 1
            next_attack = t + 1 / aps
        if b.spell_hits_s and hil:
            dmg += ADDED_PER_BL * b.copies * bl * b.skill_pct / 100 * b.spell_hits_s * DT
        if hil:
            # recovery
            if t < leech_until or b.spell_hits_s:
                if b.es_leech and E > 0:
                    es = min(E, es + leech_rate * E * DT)
                else:
                    life = min(L, life + leech_rate * L * DT)
            if not b.vaal_pact:
                life = min(L, life + b.regen * L * DT)
                if life_rch_start is not None:
                    life = min(L, life + rch_rate * L * DT)
                    if life >= L:
                        life_rch_start = None
            if es_rch_start is not None:
                es = min(E, es + rch_rate * E * DT)
                if es >= E:
                    es_rch_start = None
            # Blood Loss lifetime
            if b.mode == "window":
                while pays and pays[0][0] <= t - b.duration:
                    bl -= pays.pop(0)[1]
                bl = max(bl, 0.0)
            elif b.mode == "refresh" and t - last_pay >= b.duration:
                bl, pays = 0.0, []
            min_life = min(min_life, life / L)
            bl_sum += bl * DT
        t += DT
    units = dmg / b.fight / RARE_HIT * 100
    return {"units": units, "uses_s": uses / b.fight, "pay_s": paid / b.fight, "bl_avg": bl_sum / b.fight,
            "min_life": min_life}


def vs_rare(b: Build) -> float:
    r = run(replace(b, weapon="rare", copies=1, spell_hits_s=0.0))
    return run(b)["units"] / r["units"]


WC = dict(inc_as=-0.66, skill_pct=2060.0)       # Worldcutter host (as PR 93 sim)
REF = Build(life=6_500.0, copies=2, leech="pob", vaal_pact=True, afterimages=12, **WC)   # PR 93-style double Hiltless WC

ES = dict(es=8_000.0, recharge="es", inc_recharge=2.0, faster_start=1.5)   # GUESS: hybrid, Prayers for Rain
WC2 = dict(life=6_500.0, copies=2, afterimages=12)
BEST = Build(inc_as=-0.32, skill_pct=2060.0, **ES, **WC2)          # Worldcutter +100% attack speed over the PR 93 sim

CASES: list[tuple[str, str, Build]] = [
    ("reference", "PR 93 shape: 2x Hiltless Worldcutter, Vaal Pact, PoB leech model, A=12, 6.5k", REF),
    ("recovery", "PR 93 shape under the poe2db leech keyword (one instance, 3 s under Vaal Pact)",
     replace(REF, leech="keyword")),
    ("recovery", "drop Vaal Pact: plain leech (keyword) + 3%/s regen", Build(regen=0.03, **WC, **WC2)),
    ("recovery", "Energy Shield 8k pays the bill (Prayers for Rain recharge), life leech on life", Build(**ES, **WC, **WC2)),
    ("recovery", "ES pays, Essentia Sanguis (life leech becomes ES leech)", Build(es_leech=True, **ES, **WC, **WC2)),
    ("recovery", "Eternal Youth life recharge (interrupted by every payment)",
     Build(recharge="life", regen=0.03, **WC, **WC2)),
    ("speed", "drop Vaal Pact + regen, Worldcutter +100% attack speed", Build(regen=0.03, inc_as=-0.32, skill_pct=2060.0, **WC2)),
    ("speed", "ES pays, Worldcutter +100% attack speed (BEST)", BEST),
    ("speed", "ES pays, Worldcutter +200% attack speed", replace(BEST, inc_as=0.02)),
    ("pool", "BEST with ES 5k, life 5k (more realistic hybrid)", replace(BEST, es=5_000.0, life=5_000.0)),
    ("copies", "BEST with one Hiltless", replace(BEST, copies=1)),
    ("host", "ES pays, fast Strike host (150%, +50% speed)", Build(**ES, life=6_500.0, copies=2, afterimages=12)),
    ("free hits", "BEST without Echoing Strikes (A=0)", replace(BEST, afterimages=0)),
    ("free hits", "BEST + 5 Shades repeating each use (h = 3.5)", replace(BEST, hits_per_use=3.5)),
    ("free hits", "BEST + 4 triggered consumer spell hits/s (gated)", replace(BEST, spell_hits_s=4.0)),
]


def main() -> None:
    ref = run(REF)["units"]
    ref_refresh = run(replace(REF, mode="refresh"))["units"]
    print("| family | case | uses/s | paid/s | avg Blood Loss | min life | vs PR 93 shape (5 s window) "
          "| vs PR 93 shape (refreshed total) |")
    print("|---|---|---|---|---|---|---|---|")
    for fam, name, b in CASES:
        r = run(b)
        rr = run(replace(b, mode="refresh"))["units"]
        print(f"| {fam} | {name} | {r['uses_s']:.2f} | {r['pay_s']:,.0f} | {r['bl_avg']:,.0f} | {r['min_life']:.0%} "
              f"| x{r['units'] / ref:.2f} | x{rr / ref_refresh:.2f} |")


if __name__ == "__main__":
    main()
