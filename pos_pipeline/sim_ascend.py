"""Infiltrator vs Deadeye vs Smith of Kitava for Sand Stance Worldcutter on a rare 2H sword, no Oro's
(docs/ascendancy-worldcutter.md).

Tooltip arithmetic, untested. Unit: % attack damage per second on one target, so the weapon cancels out (all three
hold the same rare sword). Without Oro's there is no free Frenzy, so Frenzy income per Echoing cast is the variable that
decides the afterimage count (afterimages = 2 + Frenzy consumed).

Sources: Echoing Strikes and Worldcutter (poe2db, 2026-11-29); Sniper's Mark 6 s cooldown and Called Shots "every five
seconds" / "Mark another Enemy ... when Consumed" (PoB Data); Avidity and Thrilling Chase (PoB tree); Expert Planning
and Scapegoat (owner's showcase paste); Kitavan Imprint +60% Glory (Smith text, earlier thread). Guesses are marked.

Run: python -m pos_pipeline.sim_ascend
"""
from __future__ import annotations

from dataclasses import dataclass, replace

WC_PCT = 2060.0          # Worldcutter, 3 stages, sum rule
SANDSTORM = 8 * 111.0    # Sand Stance Sandstorm, 8 hits (not copied by afterimages unless echo_sand)
USE_TIME = 2.67 / 1.5    # 50% increased attack speed
ECHO_CD = 12.8
MARK_CD = 6.0            # Sniper's Mark
CALLED_SHOTS = 5.0       # "Applies a socketed Mark ... every five seconds"; on consume it moves to ANOTHER enemy
MAX_FRENZY = 8           # 3 + Fervour 2 + Frenetic + Prize of the Hunt + Savagery
SHADES = 5               # 3 + Dissimulation + Deceptive Coin (main tree, any class)
ECLIPSE_MAX = 0.03 * 30  # 3% more per Darkness in an Ambush, 30 Darkness
ECLIPSE_UPTIME = 0.7     # GUESS: share of the fight under Eclipse
COMBAT_FRENZY_CD = 5.1   # Combat Frenzy L20 6.1 s, Q20 -1 s (PoB: -50 ms per quality); needs Freeze/Electrocute/Pin
# "chance when you gain a Frenzy Charge to gain an additional Frenzy Charge" (one stat, so sources add; cap 100%):
AVIDITY, OPILOTI, KRAITYN, FRENETIC = 0.5, 0.5, 0.15, 0.10   # Deadeye / weapon Soul Core / gloves Idol / tree


@dataclass(frozen=True)
class Asc:
    name: str
    cdr: float = 1.0               # cooldown recovery multiplier (Echoing and Sniper's Mark)
    echo_uses: int = 1             # stored Echoing uses
    parallel_recharge: bool = False  # True: each stored use recharges on its own (rate x uses). Default: one at a time
    called_shots: bool = False
    manual_mark_too: bool = False  # hand-cast Mark alongside Called Shots (UNVERIFIED: Mark limit per target)
    extra: float = 0.0             # summed "additional Frenzy Charge" chance (Avidity, Opiloti's core, Kraityn, Frenetic)
    combat_frenzy: bool = False    # Combat Frenzy with a Freeze source (cold on the sword); boss re-freeze UNVERIFIED
    thrilling: bool = False        # 50% chance to double consumed-Frenzy benefit
    glory_more: float = 0.0        # Kitavan Imprint: +60% Glory -> longer Eclipse uptime (GUESS: linear)
    sand_frenzy: float = 1.0       # Frenzy spent per Echoing cycle by Sand Scour to enter Sand Stance
    frenzy_override: float | None = None   # force Frenzy per cast (Oro's-level income = MAX_FRENZY)
    echo_sand: bool = False
    uptime: float = ECLIPSE_UPTIME
    shades: int = SHADES


def frenzy_rate(a: Asc) -> float:
    if a.called_shots:
        r = 1 / CALLED_SHOTS + (a.cdr / MARK_CD if a.manual_mark_too else 0.0)
    else:
        r = a.cdr / MARK_CD
    if a.combat_frenzy:
        r += 1 / COMBAT_FRENZY_CD
    return r * (1 + min(1.0, a.extra))


def echo_rate(a: Asc) -> float:
    """Empowered uses per second."""
    return (a.echo_uses if a.parallel_recharge else 1) * a.cdr / ECHO_CD


def frenzy_per_cast(a: Asc) -> float:
    if a.frenzy_override is not None:
        return a.frenzy_override
    return max(0.0, min(MAX_FRENZY, frenzy_rate(a) / echo_rate(a) - a.sand_frenzy))


def afterimages(a: Asc) -> float:
    return 2 + frenzy_per_cast(a) * (1.5 if a.thrilling else 1.0)


def eclipse(a: Asc) -> float:
    return 1 + ECLIPSE_MAX * min(1.0, a.uptime * (1 + a.glory_more))


def dps(a: Asc) -> dict[str, float]:
    base = (WC_PCT + SANDSTORM) / USE_TIME
    echoed = WC_PCT + (SANDSTORM if a.echo_sand else 0.0)
    echo = 0.5 * afterimages(a) * echoed * echo_rate(a)
    mult = (1 + 0.5 * a.shades) * eclipse(a)
    burst = (WC_PCT + SANDSTORM + 0.5 * afterimages(a) * echoed) * mult   # one empowered use
    return {"F": frenzy_per_cast(a), "A": afterimages(a), "echo_per_s": echo_rate(a),
            "total": (base + echo) * mult, "burst": burst}


INFILTRATOR = Asc("Infiltrator", cdr=1.3, echo_uses=2)
DEADEYE = Asc("Deadeye", called_shots=True, extra=AVIDITY, thrilling=True)
SMITH = Asc("Smith of Kitava", glory_more=0.6)
ASCS = (INFILTRATOR, DEADEYE, SMITH)


def cases() -> list[tuple[str, Asc]]:
    out = []
    for a in ASCS:
        out.append(("Sniper's Mark only (default)", a))
    out += [
        ("Infiltrator, stored uses recharge in parallel", replace(INFILTRATOR, parallel_recharge=True)),
        ("Deadeye, hand-cast Mark also sits on the boss", replace(DEADEYE, manual_mark_too=True)),
        ("Deadeye, no Sand Stance Frenzy cost", replace(DEADEYE, sand_frenzy=0)),
        ("Smith, Glory edge removed (Eclipse uptime equal)", replace(SMITH, glory_more=0.0)),
        ("Infiltrator, Eclipse uptime already full (Smith's Glory edge worth nothing)", replace(INFILTRATOR, uptime=1.0)),
        ("Deadeye, Eclipse uptime already full", replace(DEADEYE, uptime=1.0)),
    ]
    gear = OPILOTI + KRAITYN + FRENETIC
    for a in ASCS:
        out.append(("max plan: + Opiloti's core, Kraityn idol, Combat Frenzy", replace(a, extra=a.extra + gear, combat_frenzy=True)))
    for a in (DEADEYE, SMITH):
        out.append(("max plan + Golem Hunger +1 limit, only if it survives the swap back to the sword (UNLIKELY)",
                    replace(a, extra=a.extra + gear, combat_frenzy=True, shades=SHADES + 1)))
    for a in ASCS:
        out.append(("Oro's-level income: 8 Frenzy every cast", replace(a, frenzy_override=MAX_FRENZY)))
    return out


def report() -> str:
    out = ["| ascendancy | case | Frenzy/cast | afterimages | empowered uses/min | Shades | burst (one use) | %/s |"
           " %/s without Shades |",
           "|---|---|---|---|---|---|---|---|---|"]
    for case, a in cases():
        d, d0 = dps(a), dps(replace(a, shades=0))
        out.append(f"| {a.name} | {case} | {d['F']:.1f} | {d['A']:.1f} | {60 * d['echo_per_s']:.1f} | {a.shades} | "
                   f"{d['burst']:,.0f}% | {d['total']:,.0f}% | {d0['total']:,.0f}% |")
    return "\n".join(out)


if __name__ == "__main__":
    print(report())
