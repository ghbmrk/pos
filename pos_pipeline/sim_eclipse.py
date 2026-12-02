"""Eclipse cycle: uptime vs damage during Eclipse (docs/eclipse-cycle.md).

Time-step sim of one boss fight on the Deadeye max-Frenzy build (pos_pipeline/sim_ascend.py): Glory, Darkness, drain and
crits, for each choice of skill inside and outside Eclipse. Tooltip arithmetic, untested; unknowns are switches.

Sourced (poe2db 1.0 text, earlier docs): Eclipse "Build Glory by gaining Darkness", needs 100 Glory, attacks count as
from Stealth and "expending maximum Darkness", Shade durations paused; "After the first 4 seconds, drains 6 Darkness per
second, increasing by 40% each second". Grim Bargain "Gain 5 Darkness on Critical Hit". Darkness max 30. Shades copy only
Ambushing attacks, so outside Eclipse they don't copy. Assumed: Eclipse ends when Darkness reaches 0.

Run: python -m pos_pipeline.sim_eclipse
"""
from __future__ import annotations

from dataclasses import dataclass, replace

from . import sim_ascend as A

DT = 0.02
FIGHT = 120.0
GLORY_COST = 100.0
DARK_MAX = 30
GRIM = 5.0
DRAIN0, DRAIN_GROWTH, DRAIN_DELAY = 6.0, 1.4, 4.0
AMBUSH = 1 + 0.03 * DARK_MAX


@dataclass(frozen=True)
class Skill:
    name: str
    pct_per_s: float     # % attack damage per second on one target (own hits)
    hits_per_s: float    # crit-eligible hit events per second on the boss (own hits)


WC_USE = A.USE_TIME
WORLDCUTTER = Skill("Worldcutter", (A.WC_PCT + A.SANDSTORM) / WC_USE, 9 / WC_USE)      # 1 hit + 8 Sandstorm hits
CYCLONE = Skill("Cyclone", 78 / 0.13, 1 / 0.13)                                         # L20 78%, ~0.13 s per hit
SKILLS = (WORLDCUTTER, CYCLONE)


@dataclass(frozen=True)
class World:
    crit: float = 0.7                 # GUESS
    glory_per_dark: float = 1.0       # UNPUBLISHED
    glory_in_eclipse: bool = False    # UNPUBLISHED (judged ~60-70% that it doesn't)
    overflow_counts: bool = True      # Darkness gained at a full pool still builds Glory (UNPUBLISHED)
    shroud_idle: float = 1.5          # if overflow doesn't count: idle time to re-enter Stealth, then an Ambush spends the pool
    shades: int = A.SHADES
    afterimages: float = 14.0         # Deadeye max plan
    echo_cd: float = A.ECHO_CD
    start_glory: float = 100.0        # banked before the fight


def run(inside: Skill, outside: Skill, w: World = World()) -> dict[str, float]:
    t, glory, dark, ecl, ecl_t = 0.0, w.start_glory, float(DARK_MAX), False, 0.0
    dmg, up, echo_ready, idle = 0.0, 0.0, 0.0, 0.0
    copies = 1 + w.shades
    while t < FIGHT:
        if not ecl and glory >= GLORY_COST:
            ecl, ecl_t, glory = True, 0.0, glory - GLORY_COST
        sk = inside if ecl else outside
        if ecl:
            crits = sk.hits_per_s * copies * w.crit * DT
            gain = GRIM * crits
            dmg += sk.pct_per_s * (1 + 0.5 * w.shades) * AMBUSH * DT
            if t >= echo_ready and inside is WORLDCUTTER:   # empowered Worldcutter, timed into Eclipse
                dmg += 0.5 * w.afterimages * A.WC_PCT * (1 + 0.5 * w.shades) * AMBUSH
                dark = min(DARK_MAX, dark + GRIM * w.afterimages * (1 + w.shades) * w.crit)
                echo_ready = t + w.echo_cd
            room = DARK_MAX - dark
            if w.glory_in_eclipse:
                glory += w.glory_per_dark * (gain if w.overflow_counts else min(gain, room))
            drain = DRAIN0 * DRAIN_GROWTH ** (ecl_t - DRAIN_DELAY) * DT if ecl_t > DRAIN_DELAY else 0.0
            dark = min(DARK_MAX, dark + gain) - drain
            up += DT
            ecl_t += DT
            if dark <= 0:
                ecl, dark = False, 0.0
        else:
            if idle > 0:                       # standing still to regain Stealth (no damage)
                idle -= DT
                if idle <= 0:
                    dark = 0.0                 # Ambush out of Stealth spends the pool
            else:
                crits = sk.hits_per_s * w.crit * DT
                gain = GRIM * crits
                room = DARK_MAX - dark
                glory += w.glory_per_dark * (gain if w.overflow_counts else min(gain, room))
                dark = min(DARK_MAX, dark + gain)
                dmg += sk.pct_per_s * DT
                if not w.overflow_counts and dark >= DARK_MAX:
                    idle = w.shroud_idle
        t += DT
    return {"uptime": up / FIGHT, "pct_per_s": dmg / FIGHT}


def report(worlds: list[tuple[str, World]] | None = None) -> str:
    worlds = worlds or [
        ("default: crit 70%, 1 Glory per Darkness, no Glory in Eclipse, overflow counts", World()),
        ("crit 100%", World(crit=1.0)),
        ("crit 40%", World(crit=0.4)),
        ("0.5 Glory per Darkness", World(glory_per_dark=0.5)),
        ("Smith +60% Glory (1.6 per Darkness)", World(glory_per_dark=1.6)),
        ("Glory builds during Eclipse", World(glory_in_eclipse=True)),
        ("overflow doesn't count (Shroud 1.5 s idle to spend)", World(overflow_counts=False)),
    ]
    out = ["| world | inside Eclipse | outside | uptime | %/s |", "|---|---|---|---|---|"]
    for name, w in worlds:
        res = sorted(((run(i, o, w), i, o) for i in SKILLS for o in SKILLS), key=lambda r: -r[0]["pct_per_s"])
        for k, (r, i, o) in enumerate(res):
            mark = "**" if k == 0 else ""
            out.append(f"| {name if k == 0 else ''} | {mark}{i.name}{mark} | {mark}{o.name}{mark} | "
                       f"{r['uptime']:.0%} | {mark}{r['pct_per_s']:,.0f}%{mark} |")
    return "\n".join(out)


if __name__ == "__main__":
    print(report())
