"""Echoing Strikes on one massive Strike: burst and cycle-DPS calculator (docs/build-sword-single-hit-echo.md).

Hosts are 1.0 or channelled skills PoB can't time, so this is arithmetic on tooltip numbers (poe2db 1.0, pinned PoB
0.5 skill data). Damage is relative: one plain hit of the same host = 1 for burst; one plain host spam rotation = 1 for
cycle DPS. Generic scaling (gear, tree, supports) multiplies every row equally and is left out.

Run: python -m pos_pipeline.sim_single_hit
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace

# ---- facts (tooltips) -------------------------------------------------------------------------------
ECHO_CD = 12.8           # Echoing Strikes cooldown (poe2db 1.0)
ECHO_CAST = 0.8
ECHO_LESS = 0.5          # afterimages deal 50% less
ECHO_BASE = 2            # 2 afterimages + 1 per Frenzy Charge consumed
THRILLING = 1.5          # Deadeye Thrilling Chase: 50% chance a consumed charge's benefit doubles (expected value)
WC_L13 = 2.82            # Worldcutter attack damage at gem level 13 (poe2db 1.0)
WC_L13_TO_L20 = 1.405    # level 13 -> 20 ratio of comparable strikes in PoB 0.5 data (Boneshatter 2.22 -> 3.12)
WC_STAGES = 3
WC_MORE_PER_STAGE = 2.10  # 200% more per additional stage, +10% at 20% quality
WC_TIME = 2.67 + 0.35    # own attack time (charge to max stages, assumed) + release
PS_PERFECT = 11.32       # Perfect Strike, perfectly timed, gem level 20 (PoB 0.5 / poe2db)
PS_WOO = 1.35            # Window of Opportunity: 35% more when released with Perfect Timing
PS_SPEED = 0.30          # Perfect Strike attack speed 30% of base
MACE_APS = 1.10 * 1.2    # good 2H mace base APS with 20% increased attack speed (estimate)
SWAP = 0.25              # seconds per weapon-set swap (estimate, as sim_oro)


@dataclass(frozen=True)
class Case:
    host: str = "worldcutter"     # worldcutter | perfect_strike_swap
    frenzy: int = 8               # max Frenzy consumed per Echoing cast
    deadeye: bool = False         # Thrilling Chase doubles afterimage gain per charge (assumed to apply)
    hit_share: float = 1.0        # share of afterimages whose hit reaches a single boss
    ambush: float = 1.0           # Eclipse/Darkness Ambush multiplier on the empowered hit (about 2 at 30 Darkness)
    ambush_inherit: bool = True   # afterimages carry the Ambush (and other per-use Empowers)
    stage_rule: str = "sum"       # sum: 1 + 2.1 x (stages - 1); product: 3.1 ^ (stages - 1)
    cdr: float = 0.0              # increased cooldown recovery on Echoing Strikes


def afterimages(c: Case) -> float:
    return ECHO_BASE + c.frenzy * (THRILLING if c.deadeye else 1.0)


def host_hit(c: Case) -> tuple[float, float]:
    """(attack damage of one max-power hit, seconds per hit) for the host."""
    if c.host == "worldcutter":
        base = WC_L13 * WC_L13_TO_L20
        n = WC_STAGES - 1
        mult = 1 + WC_MORE_PER_STAGE * n if c.stage_rule == "sum" else (1 + WC_MORE_PER_STAGE) ** n
        return base * mult, WC_TIME
    if c.host == "perfect_strike_swap":
        return PS_PERFECT * PS_WOO, 1 / (MACE_APS * PS_SPEED)
    raise ValueError(c.host)


def burst(c: Case) -> float:
    """Empowered hit plus its afterimages, relative to one plain hit of the host."""
    after = afterimages(c) * ECHO_LESS * c.hit_share * (c.ambush if c.ambush_inherit else 1.0)
    return c.ambush + after


def cycle_gain(c: Case) -> float:
    """Damage per second with one Echoing cast per cooldown, relative to spamming the plain host."""
    dmg, t = host_hit(c)
    period = ECHO_CD / (1 + c.cdr)
    overhead = ECHO_CAST + (2 * SWAP if c.host == "perfect_strike_swap" else 0.0)
    hits = max(period - overhead, t) / t           # host hits per cycle, fractional
    return (hits - 1 + burst(c)) / hits * (period - overhead) / period


def rows() -> list[tuple[str, Case]]:
    b = Case()
    return [
        ("Worldcutter, F=8", b),
        ("+ Deadeye Thrilling Chase", replace(b, deadeye=True)),
        ("+ Eclipse Ambush x2, inherited", replace(b, deadeye=True, ambush=2.0)),
        ("  Ambush not inherited", replace(b, deadeye=True, ambush=2.0, ambush_inherit=False)),
        ("  half the afterimages miss", replace(b, deadeye=True, ambush=2.0, hit_share=0.5)),
        ("  stages multiply", replace(b, deadeye=True, ambush=2.0, stage_rule="product")),
        ("  +50% Echoing cooldown recovery", replace(b, deadeye=True, ambush=2.0, cdr=0.5)),
        ("Perfect Strike via weapon swap, F=8", Case(host="perfect_strike_swap")),
        ("  + Deadeye, Ambush x2", Case(host="perfect_strike_swap", deadeye=True, ambush=2.0)),
    ]


def report() -> str:
    out = ["| case | afterimages | hit (attack dmg) | burst x | cycle DPS x |", "|---|---|---|---|---|"]
    for name, c in rows():
        dmg, _ = host_hit(c)
        out.append(f"| {name} | {afterimages(c):.0f} | {dmg * 100:,.0f}% | {burst(c):.1f} | {cycle_gain(c):.2f} |")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> None:
    argparse.ArgumentParser(description=__doc__).parse_args(argv)
    print(report())


if __name__ == "__main__":
    main()
