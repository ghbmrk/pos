"""Hiltless self-Blood-Loss under Echoing Strikes (docs/build-hiltless-blood-loss.md).

Time-step sim of one single-target fight. Hiltless (2H sword) makes the player a Blood Loss host: every attack use
costs 8% maximum life, that life loss is stored as Blood Loss, and a skill that consumes Blood-Soaked gains 0.6 added
physical damage per point of Blood Loss. Atziri's Acuity gives Vaal Pact, so leech is the only life recovery.
Tooltip arithmetic, untested 1.0 content; unknowns are switches.

Sourced (poe2db, fetched 2026-12-04):
- Hiltless (Arced Blade, 60-109 phys, 1.46 APS, req 27): "99% increased Physical Damage", "12% increased Attack Speed",
  "You are Blood-Soaked", "Skill that consume Blood-Soaked deal 4 to 8 Added Physical Damage per 10 Blood Loss you
  have", "Take Physical Damage equal to 8% of your maximum Life when you use an Attack", "Physical damage taken this way
  causes Blood Loss".
- Blood Loss keyword: "All Physical damage over time taken by a target (including Bleeding) is accumulated as Blood
  Loss." The enemy-side payoffs (Herald of Blood, Herald of the Royal Queen, Bloodhound's Mark) read a running total.
- Atziri's Acuity: "Leech 10% of Physical Attack Damage as Life", Vaal Pact.
- Vaal Pact: "50% more amount of Life Leeched", "Leech Life 67% less quickly", "Cannot Recover Life other than from
  Leech", "Life Leech effects are not removed when Unreserved Life is Filled".
- Echoing Strikes: "Creates 2 afterimages and 1 additional afterimage per Frenzy Charge Consumed", "50% less damage
  with Afterimages", 12.8 s cooldown, 0.8 s cast (owner screenshot 2026-11-24).
- Leech limits, PoB-PoE2 dev (Modules/Data.lua, Data/Misc.lua): an instance recovers 2% of life per second, one
  instance holds at most 10% of life, total leech recovery is capped at 20% of life per second.
Assumed (switches): no public skill consumes Blood-Soaked, so the consumer is a generic Strike; afterimages do not
pay the 8% cost but do leech; the self-damage is not mitigated; additive cloning (1 + 0.5A + 0.5S).

Run: python -m pos_pipeline.sim_hiltless
"""
from __future__ import annotations

from dataclasses import dataclass, replace

DT = 0.01
HILTLESS_HIT = (60 + 109) / 2 * 1.99         # local average physical per hit
HILTLESS_APS = 1.46 * 1.12
COST = 0.08                                  # of max life per attack use
ADDED_PER_BL = 0.6                           # 4-8 per 10
LEECH = 0.10 * 1.5                           # Atziri's 10%, Vaal Pact 50% more
INSTANCE_RATE = 0.02 * (1 - 0.67)            # of life per second, Vaal Pact 67% less quickly
INSTANCE_CAP = 0.10                          # of life
ECHO_CD, ECHO_CAST = 12.8, 0.8
REF_WORLDCUTTER_NO_SHADES = 11_300 / 3.5     # %/s sword units: Deadeye additive, Shade factor (1 + 0.5 x 5) removed


@dataclass(frozen=True)
class World:
    mode: str = "tau"              # "reset": consuming clears Blood Loss; "tau": decays; "none": never decays;
                                   # bleed-like (owner 2026-12-04): "window": each payment lasts `duration` s then drops off;
                                   # "refresh": the total holds while paying, cleared `duration` s after the last payment
    duration: float = 5.0          # s, bleed-like modes (PoB-PoE2 Data/Misc.lua BaseBleedingDuration = 5)
    tau: float = 4.0               # s, exponential time constant for mode "tau"
    bank: bool = False             # reset only: fast non-consuming builder, one Echo-empowered consumer per cycle
    images_read_bl: bool = True    # reset only: afterimages see the Blood Loss the main hit consumed
    life: float = 8_000.0
    inc_as: float = 0.5            # increased attack speed on top of Hiltless
    skill_pct: float = 150.0       # consumer Strike attack damage %
    mult: float = 12.0             # GUESS: every other multiplier on a hit (increased phys, more, crit average)
    max_leech: float = 0.20        # of life per second
    afterimages: int = 12
    images_leech: bool = True
    floor: float = 0.30            # do not attack if the cost would drop life below this fraction
    fight: float = 60.0
    rare_hit: float = 370.0        # GUESS: local average hit of a good rare 2H sword, for sword units
    weapon: str = "hiltless"       # "rare": same rotation on a rare sword, no cost, no Blood Loss
    copies: int = 1                # 2 = two Hiltless via Giant's Blood: cost, Blood Loss and added-per-Blood-Loss each x2


def run(w: World) -> dict:
    hiltless = w.weapon == "hiltless"
    base = HILTLESS_HIT if hiltless else w.rare_hit
    aps = (HILTLESS_APS if hiltless else 1.6) * (1 + w.inc_as)
    L = w.life
    life, bl, t = L, 0.0, 0.0
    leech: list[float] = []        # remaining amount per instance
    payments: list[tuple[float, float]] = []   # (time, amount), "window" mode
    last_pay = -1e9
    next_attack, echo_ready, empowered, casting_until = 0.0, 0.0, False, -1.0
    dmg = uses = 0.0
    min_life, life_area, peak_hit, bl_peak = L, 0.0, 0.0, 0.0

    def hit(bl_now: float, weight: float, consumer: bool) -> float:
        added = ADDED_PER_BL * w.copies * bl_now if (hiltless and consumer) else 0.0
        return (base + added) * w.skill_pct / 100 * w.mult * weight

    while t < w.fight:
        if t >= echo_ready and not empowered and t >= casting_until:
            casting_until, empowered, echo_ready = t + ECHO_CAST, True, t + ECHO_CAST + ECHO_CD
        if t >= casting_until and t >= next_attack and (not hiltless or life - COST * w.copies * L >= w.floor * L):
            consumer = not w.bank or empowered
            if hiltless:
                life -= COST * w.copies * L
                bl += COST * w.copies * L
                payments.append((t, COST * w.copies * L))
                last_pay = t
            main = hit(bl, 1.0, consumer)
            images = 0.0
            if empowered and consumer:
                images_bl = bl if (w.mode != "reset" or w.images_read_bl) else 0.0
                images = hit(images_bl, 0.5 * w.afterimages, True)
                empowered = False
            dmg += main + images
            peak_hit = max(peak_hit, main)
            uses += 1
            if hiltless:
                leech.append(min(LEECH * main, INSTANCE_CAP * L))
                if images and w.images_leech:
                    leech.extend([min(LEECH * images / w.afterimages, INSTANCE_CAP * L)] * w.afterimages)
                if consumer and w.mode == "reset":
                    bl = 0.0
            next_attack = t + 1 / aps
        if hiltless:
            rate = min(len(leech) * INSTANCE_RATE * L, w.max_leech * L)
            per = rate * DT / len(leech) if leech else 0.0
            got = 0.0
            for i, rem in enumerate(leech):
                take = min(rem, per)
                leech[i] = rem - take
                got += take
            leech = [x for x in leech if x > 1e-9]
            life = min(L, life + got)
            if w.mode == "tau":
                bl *= 1 - DT / w.tau
            elif w.mode == "window":
                while payments and payments[0][0] <= t - w.duration:
                    bl -= payments.pop(0)[1]
                bl = max(bl, 0.0)
            elif w.mode == "refresh" and t - last_pay >= w.duration:
                bl = 0.0
            bl_peak = max(bl_peak, bl)
            min_life = min(min_life, life)
        life_area += life * DT
        t += DT
    pct_s = dmg / w.fight / w.mult / base * 100          # % attack damage per second, own-weapon units
    sword_units = dmg / w.fight / w.mult / w.rare_hit * 100
    return {
        "dps": dmg / w.fight,
        "uses_s": uses / w.fight,
        "pct_s": pct_s,
        "sword_units": sword_units,
        "vs_worldcutter": sword_units / REF_WORLDCUTTER_NO_SHADES,
        "bl_peak": bl_peak,
        "peak_hit": peak_hit,
        "min_life": min_life / L,
        "avg_life": life_area / w.fight / L,
    }


CASES = [
    ("reset, every hit consumes", World(mode="reset")),
    ("reset, bank then Echo dump", World(mode="reset", bank=True)),
    ("reset, bank, afterimages see 0", World(mode="reset", bank=True, images_read_bl=False)),
    ("decay, tau 4 s", World(mode="tau")),
    ("no decay, 60 s fight", World(mode="none")),
    ("no decay, 20 s fight", World(mode="none", fight=20.0)),
]


def main() -> None:
    rare = run(World(weapon="rare"))
    print(f"rare 2H sword, same Strike and Echo: {rare['sword_units']:,.0f} sword units/s "
          f"(x{rare['vs_worldcutter']:.2f} Worldcutter, no Shades)")
    print("| case | life | uses/s | peak Blood Loss | sword units/s | vs rare | vs Worldcutter | min life | avg life |")
    print("|---|---|---|---|---|---|---|---|---|")
    rows = [(n, w) for n, w in CASES]
    rows += [(f"decay tau 4 s, life {L:,.0f}", World(life=L)) for L in (5_000.0, 12_000.0)]
    rows += [("decay tau 4 s, +100% attack speed", World(inc_as=1.0)),
             ("decay tau 4 s, leech cap 30%/s", World(max_leech=0.30)),
             ("decay tau 4 s, multiplier 6 (weak gear)", World(mult=6.0)),
             ("decay tau 4 s, 0 afterimages", World(afterimages=0)),
             ("no decay, 0 afterimages", World(mode="none", afterimages=0)),
             ("Worldcutter consumer (support), reset", World(mode="reset", inc_as=-0.66, skill_pct=2060.0)),
             ("Worldcutter consumer (support), tau 4 s", World(inc_as=-0.66, skill_pct=2060.0)),
             ("Worldcutter consumer (support), no decay 60 s", World(mode="none", inc_as=-0.66, skill_pct=2060.0)),
             ("two Hiltless, Worldcutter consumer, tau 4 s", World(inc_as=-0.66, skill_pct=2060.0, copies=2)),
             ("two Hiltless, Worldcutter consumer, no decay 60 s",
              World(mode="none", inc_as=-0.66, skill_pct=2060.0, copies=2)),
             ("two Hiltless, Worldcutter consumer, tau 4 s, 0 afterimages",
              World(inc_as=-0.66, skill_pct=2060.0, copies=2, afterimages=0)),
             ("two Hiltless, reset every hit", World(mode="reset", copies=2)),
             ("two Hiltless, reset, bank then dump", World(mode="reset", bank=True, copies=2)),
             ("two Hiltless, decay tau 4 s", World(copies=2)),
             ("two Hiltless, no decay 60 s", World(mode="none", copies=2)),
             ("two Hiltless, tau 4 s, 0 afterimages", World(copies=2, afterimages=0))]
    for name, w in rows:
        r = run(w)
        base = run(replace(w, weapon="rare"))
        print(f"| {name} | {w.life:,.0f} | {r['uses_s']:.2f} | {r['bl_peak']:,.0f} | {r['sword_units']:,.0f} | "
              f"x{r['sword_units'] / base['sword_units']:.1f} | x{r['vs_worldcutter']:.2f} | "
              f"{r['min_life']:.0%} | {r['avg_life']:.0%} |")


if __name__ == "__main__":
    main()
