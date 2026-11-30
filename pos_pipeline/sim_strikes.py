"""Quarterstaff Strikes for the Ako's Answer bell turret (docs/ako-strikes.md).

Tooltip arithmetic (poe2db 1.0, fetched 2026-11-30) plus flagged guesses (spin count, dash time, coverage).
Score = % attack damage per second on one target: Hollow shockwaves + Tempest shockwaves + the Strike's own damage.
Shockwaves per second = bells x coverage x min(hit events per bell per second, cap).

Run: python -m pos_pipeline.sim_strikes
"""
from __future__ import annotations

from dataclasses import dataclass, replace

from . import sim_bells as B

AKO_APS = 1.3          # Ako's Answer "Attacks per Second: 1.30"
INC_AS = 0.5           # assumed increased attack speed from tree/gear
BELLS = 6              # 3 + 2 Ako's + 1 Overabundance II, each skill


@dataclass(frozen=True)
class Strike:
    name: str
    use_time: float        # seconds per use
    events_per_use: float  # distinct hits each covered bell takes per use
    coverage: float        # share of bells reached
    boss_per_use: float    # % attack damage dealt to the boss per use
    note: str = ""


def _aps(speed: float) -> float:
    return AKO_APS * speed * (1 + INC_AS)


def strikes() -> list[Strike]:
    tf = _aps(1.40)
    ice = _aps(1.40)
    wa = _aps(0.85)
    sp = _aps(0.75)
    return [
        # 4-use cycle: 1, 1, 3 (35% less speed), Final Strike (damage unpublished, 200% assumed)
        Strike("Tempest Flurry", (3 + 1 / 0.65) / 4 / tf, 1.5, 0.6, (140 + 140 + 3 * 90 + 200) / 4,
               "third use Strikes 3 times; +0.4 m range"),
        # 3-use cycle: 187%, 187%, final 405% at 50% less speed with +0.7 m
        Strike("Ice Strike", (2 + 2) / 3 / ice, 1.0, 0.65, (187 + 187 + 405) / 3, "final strike +0.7 m"),
        # +1 s total attack time; spin count unpublished: 4 spins assumed
        Strike("Whirling Assault", 1 / wa + 1.0, 4.0, 1.0, 163 * 4, "360 degrees, +1.4 m range, 20% more area; spins guessed"),
        # Bells are always Primed for Stun: hit a bell first, then one dashing Strike per other primed bell
        # (5 more, 0.15 s each assumed). Each dash also catches about half a neighbour.
        Strike("Staggering Palm", 1 / sp + 5 * 0.15, 1.5, 1.0, 250 * 2, "chains through every bell; boss hit ~2 times"),
    ]


def score(s: Strike) -> dict[str, float]:
    ev = s.events_per_use / s.use_time
    hollow = BELLS * s.coverage * min(ev, 1 / B.HF_CD) * B.HF_SHOCK * 100
    tempest = BELLS * s.coverage * min(ev, 1 / B.TB_CD) * B.TB_SHOCK * 100
    own = s.boss_per_use / s.use_time
    return {"events": ev, "hollow": hollow, "tempest": tempest, "own": own, "total": hollow + tempest + own}


def report() -> str:
    out = ["| Strike | hits per bell per s | Hollow | Tempest | own | total %/s | note |", "|---|---|---|---|---|---|---|"]
    for s in sorted(strikes(), key=lambda s: -score(s)["total"]):
        d = score(s)
        out.append(f"| {s.name} | {d['events']:.1f} | {d['hollow']:,.0f}% | {d['tempest']:,.0f}% | {d['own']:,.0f}% | "
                   f"{d['total']:,.0f}% | {s.note} |")
    return "\n".join(out)


# --- Sword Strikes for the initial build (Oro's Sacrifice, Smith, Echoing Strikes, 4 Shades, Eclipse) ----------
ORO_APS = 1.51 * (1 + INC_AS)
L13_TO_L20 = 1.405      # as sim_single_hit, for skills poe2db lists at L13
FLAMES = 10             # Sacrificial Flames kept up: Oro's "12% of Damage as Extra Fire per flame" is global
SHADES = 4
A = 10                  # afterimages at 8 Frenzy (Smith: no Thrilling Chase)
ECHO_CD = 12.8


@dataclass(frozen=True)
class SwordStrike:
    name: str
    pct: float            # % attack damage per hit at L20
    hits: float           # hits on one target per use
    use_time: float       # seconds per use
    note: str = ""


def sword_strikes() -> list[SwordStrike]:
    return [
        SwordStrike("Worldcutter", 20.60, 1, 2.67 / (1 + INC_AS), "3 stages, sum rule (docs/worldcutter-one-shot.md)"),
        SwordStrike("Perforate", 1.40, 6, 4 / (ORO_APS * 1.30), "3 stabs + drill (~3 hits guessed) over ~4 attack times; bleed lost (Oro's has no physical)"),
        SwordStrike("Charged Slash", 1.33 * L13_TO_L20, 1, 1 / (ORO_APS * 1.15), "Ready Stance: chaining projectiles"),
        SwordStrike("Cyclone", 0.78, 1, 1 / (ORO_APS * 3.30), "channel; Echoing on one use = a fraction of a second"),
        SwordStrike("Engage", 1.44 * L13_TO_L20, 1, 1 / ORO_APS, "explosion + Frenzy only on a Parried target"),
        SwordStrike("Bloodied Blade", 1.87, 2, 1 / ORO_APS + 0.5, "gore explosion needs Parry; bleed lost"),
        SwordStrike("Sand Scour", 2.18, 1, 1 / ORO_APS + 0.25, "Sand Disks cost a Frenzy Charge (competes with Echoing)"),
        SwordStrike("Haemorrhage", 1.03, 3, 3 / (ORO_APS * 1.25), "Rupture/gore need Bleeding: dead on Oro's"),
    ]


def sword_score(s: SwordStrike) -> float:
    """% attack damage per second: Shades on every use, Echoing on one use per 12.8 s, flames as extra fire."""
    per_use = s.pct * s.hits * 100
    base = per_use / s.use_time
    echo = 0.5 * A * per_use / max(ECHO_CD, s.use_time)
    return (base + echo) * (1 + 0.5 * SHADES) * (1 + 0.12 * FLAMES)


def sword_report() -> str:
    from .sim_compare import Layers, infernal_step
    out = ["| Strike | % per use | use time s | %/s with layers | note |", "|---|---|---|---|---|"]
    out.append(f"| Infernal Step (all tests pass) | - | ~14 | {infernal_step(Layers()):,.0f}% | whole use echoed and copied |")
    out.append(f"| Infernal Step (replay first strike only, Shades additive) | - | ~14 | "
               f"{infernal_step(Layers(echo_whole_use=False, shade_product=False)):,.0f}% | |")
    for s in sorted(sword_strikes(), key=lambda s: -sword_score(s)):
        out.append(f"| {s.name} | {s.pct * s.hits * 100:,.0f}% | {s.use_time:.2f} | {sword_score(s):,.0f}% | {s.note} |")
    return "\n".join(out)





# --- Strikes unlocked by dropping the dagger set (owner 2026-11-30): weapon set 2 holds any weapon ---------------
# Base damage = best non-rune base per type (PoB Data/Bases), x3 for a good rare's local mods (same for every type).
# Skill % = PoB Data/Skills L20 baseMultiplier; second statsets read from poe2db text, uptime of conditional parts guessed.
RARE_LOCAL = 3.0
BASES = {  # type: (base name, average damage, attacks per second)
    "2H mace": ("Ironwood Greathammer", 150.5, 1.0),
    "1H mace": ("Molten Hammer", 94.0, 1.45),
    "spear": ("Grand Spear", 70.0, 1.4),
    "quarterstaff": ("Dreaming Quarterstaff", 116.0, 1.5),
    "2H sword": ("Ultra Greatsword", 95.5, 1.3),
    "talisman": ("Jade Talisman", 126.0, 1.1),
}
ECLIPSE = 1 + 0.03 * 30     # every attack Ambushes at max Darkness (default 30)


@dataclass(frozen=True)
class AnyStrike:
    name: str
    weapon: str
    speed: float          # skill attack speed multiplier (1 + PoB attackSpeedMultiplier/100)
    per_use: float        # % attack damage on one target per use (incl. guessed share of conditional parts)
    uses_per_cycle: float = 1.0
    note: str = ""


def any_strikes() -> list[AnyStrike]:
    return [
        AnyStrike("Perfect Strike", "2H mace", 0.30, 1132, note="Perfect Timing 1,132% (normal 343%); channel"),
        AnyStrike("Boneshatter", "2H mace", 0.60, 312 + 0.5 * 724, note="shockwave 724% vs Primed/heavy stunned, half of uses"),
        AnyStrike("Armour Breaker", "2H mace", 0.80, 181),
        AnyStrike("Blood Hunt", "spear", 1.00, 243 + 487, note="payoff 487% needs Bleeding (rare spear can bleed)"),
        AnyStrike("Fangs of Frost", "spear", 0.85, 296 + 0.5 * 449, note="second hit 449%, half of uses"),
        AnyStrike("Primal Strikes", "spear", 0.80, 250 + 0.5 * 435, note="payoff 435%, half of uses"),
        AnyStrike("Rapid Assault", "spear", 0.40, 5 * 78 + 312, note="flurry hits guessed at 5 + final 312%"),
        AnyStrike("Whirling Slash", "spear", 0.70, 218, note="staged"),
        AnyStrike("Ice Strike", "quarterstaff", 1.40 * 3 / 4, (187 + 187 + 405) / 3, note="3-use cycle, final 405% at half speed"),
        AnyStrike("Tempest Flurry", "quarterstaff", 1.40, (140 + 140 + 270 + 200) / 4, note="Final Strike damage guessed 200%"),
        AnyStrike("Flicker Strike", "quarterstaff", 0.50, 327, note="+2 Strikes per Power Charge (none assumed)"),
        AnyStrike("Killing Palm", "quarterstaff", 0.75, 281),
        AnyStrike("Siphoning Strike", "quarterstaff", 1.00, 234 + 0.3 * 624, note="624% shockwave on Shocked targets, 30% of uses"),
        AnyStrike("Whirling Assault", "quarterstaff", 0.85 / 2.0, 163 * 4, note="+1 s attack time folded into speed; 4 spins guessed"),
        AnyStrike("Lunar Assault", "talisman", 1.10, 125 * 3, note="Werewolf combo, 3 hits guessed; does Echoing carry into shapeshift?"),
    ]


def any_score(s: AnyStrike) -> float:
    """Base-weapon units per second under Eclipse, with one echoed use per 12.8 s (empower must survive the swap)."""
    name, avg, aps = BASES[s.weapon]
    use_time = 1 / (aps * s.speed * (1 + INC_AS))
    base = s.per_use / use_time
    echo = 0.5 * A * s.per_use / max(ECHO_CD, use_time)
    return (base + echo) * ECLIPSE * avg * RARE_LOCAL / 100


def oro_reference() -> list[tuple[str, float]]:
    """The Oro's skills in the same units (Oro's 316 average already includes its local mods), no Shades."""
    from .sim_compare import Layers, infernal_step, W_ORO
    nos = Layers(shades=0)
    wc = SwordStrike("Worldcutter", 20.60, 1, 2.67 / (1 + INC_AS))
    wc_base = wc.pct * wc.hits * 100
    wc_pct = (wc_base / wc.use_time + 0.5 * A * wc_base / ECHO_CD) * (1 + 0.12 * FLAMES)
    return [
        ("Infernal Step (Oro's, all tests pass)", infernal_step(nos) * ECLIPSE * W_ORO / 100),
        ("Infernal Step (Oro's, replay first strike only)", infernal_step(replace(nos, echo_whole_use=False)) * ECLIPSE * W_ORO / 100),
        ("Worldcutter (Oro's, 10 flames, no Sand Stance)", wc_pct * ECLIPSE * W_ORO / 100),
    ]


def any_report() -> str:
    out = ["| Strike | weapon (base) | % per use | units/s | note |", "|---|---|---|---|---|"]
    for n, v in oro_reference():
        out.append(f"| {n} | 2H sword (Oro's) | - | {v:,.0f} | reference |")
    for s in sorted(any_strikes(), key=lambda s: -any_score(s)):
        out.append(f"| {s.name} | {s.weapon} ({BASES[s.weapon][0]}) | {s.per_use:,.0f}% | {any_score(s):,.0f} | {s.note} |")
    return "\n".join(out)


if __name__ == "__main__":
    print(report())
    print()
    print(sword_report())
    print()
    print(any_report())
