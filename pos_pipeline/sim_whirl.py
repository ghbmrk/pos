"""Whirling Blades x Darkness: the build engine under additive cloning (docs/build-additive-first-principles.md).

Time-step sim of one single-target boss fight. Whirling Blades on dual daggers; Eclipse makes every throw Ambush at
maximum Darkness; impales on an Engulfed boss and Grim Bargain crits refill Darkness and Glory. Tooltip arithmetic,
untested 1.0 content; unknowns are switches.

Sourced (poe2db 1.0 text, research/shadow-skill-text.md, fetched 2026-11-23 / 2026-12-03):
- Darkness: "Ambushing Attacks expend all of your Darkness to deal 3% more damage per Darkness expended. By default you
  have 30 maximum Darkness".
- Whirling Blades: 65% attack damage, "Added Attack Time: +0.60s", "Fires 20 projectiles", "Fires 1 additional
  projectile for each Darkness spent when Ambushing", "35% more projectiles while Dual Wielding", "Multiple knives can
  hit the same target", "250% more magnitude of Impale", "Inflicts Impale on Hit".
- Eclipse: needs 100 Glory, "Build Glory by gaining Darkness", "Attacks count as being used from Stealth and expending
  maximum Darkness", "After the first 4 seconds, drains 6 Darkness per second, increasing by 40% each second", ends
  when Darkness runs out.
- Grim Bargain: "Gain 5 Darkness on Critical Hit"; "Skills that consume Darkness count as consuming 10% increased
  amount of Darkness".
- Engulf in Darkness: "Impaling an Engulfed enemy also grants 1 Darkness" (Null Trap: 5 s cooldown, Engulf lasts 6 s).
Assumed (switches): the "count as expending" clause feeds the knife count; Eclipse does not really spend the pool;
Glory is 1 per Darkness gained and does not build during Eclipse; an impale stores 30% of the hit (x3.5 magnitude) and
each later hit extracts one, so a saturated boss takes about x2.05 per knife hit.

Run: python -m pos_pipeline.sim_whirl
"""
from __future__ import annotations

from dataclasses import dataclass, replace

DT = 0.01
FIGHT = 120.0
GLORY_COST = 100.0
DRAIN0, DRAIN_GROWTH, DRAIN_DELAY = 6.0, 1.4, 4.0
WB_PCT = 65.0
WB_BASE_KNIVES = 20
DUAL = 1.35
ADDED_TIME = 0.60
ECLIPSE_CAST = 0.75
REF_WORLDCUTTER_ADDITIVE = 11_300   # %/s sword units: prior thread's Deadeye additive sustained (rare 2H sword)


@dataclass(frozen=True)
class World:
    dark_max: float = 30.0            # SOURCED default; raising it is the open lever
    grim_bargain: bool = True         # x1.1 on Darkness counted as consumed
    hit_frac: float = 0.35            # GUESS: share of the spiral that hits one large boss
    aps: float = 1.9                  # dagger attacks/s before Added Attack Time (1.5 base, ~+27% speed)
    crit: float = 0.6                 # GUESS (daggers, crit nodes)
    impale_factor: float = 2.05       # 1 + 0.3 x 3.5 once saturated; 1.0 = impale ignored
    engulf: bool = True               # Null Trap keeps the boss Engulfed -> 1 Darkness per impale
    count_feeds_knives: bool = True   # Eclipse "count as expending" adds knives
    glory_per_dark: float = 1.0       # UNPUBLISHED
    glory_in_eclipse: bool = False    # UNPUBLISHED
    weapon_vs_sword: float = 0.5      # GUESS: dagger hit damage vs a rare 2H sword, for comparison only
    start_glory: float = 100.0


def spent(w: World) -> float:
    return w.dark_max * (1.1 if w.grim_bargain else 1.0)


def throw(w: World, ambush: bool) -> tuple[float, float]:
    """(% damage, Darkness gained) for one throw at the boss."""
    d = spent(w) if ambush else 0.0
    knives = (WB_BASE_KNIVES + (d if (ambush and w.count_feeds_knives) else 0.0)) * DUAL
    hits = knives * w.hit_frac
    dmg = hits * WB_PCT * (1 + 0.03 * d) * w.impale_factor
    gain = hits * (1.0 if w.engulf else 0.0) + hits * w.crit * 5.0 * (1 if w.grim_bargain else 0)
    return dmg, gain


def run(w: World = World()) -> dict[str, float]:
    period = 1 / w.aps + ADDED_TIME
    t, glory, dark, ecl, ecl_t, next_throw, busy = 0.0, w.start_glory, w.dark_max, False, 0.0, 0.0, 0.0
    dmg = up = 0.0
    windows: list[float] = []
    while t < FIGHT:
        if not ecl and glory >= GLORY_COST and busy <= 0:
            ecl, ecl_t, glory, dark, busy = True, 0.0, glory - GLORY_COST, max(dark, 1.0), ECLIPSE_CAST
            next_throw = t + ECLIPSE_CAST
        if t >= next_throw:
            d, g = throw(w, ambush=ecl)
            dmg += d
            dark = min(w.dark_max, dark + g)
            if not ecl or w.glory_in_eclipse:
                glory = min(GLORY_COST * 2, glory + g * w.glory_per_dark)
            next_throw = t + period
        if ecl:
            up += DT
            if ecl_t > DRAIN_DELAY:
                dark -= DRAIN0 * DRAIN_GROWTH ** (ecl_t - DRAIN_DELAY) * DT
            ecl_t += DT
            if dark <= 0:
                ecl, dark = False, 0.0
                windows.append(ecl_t)
        busy -= DT
        t += DT
    pct_s = dmg / FIGHT
    return {
        "uptime": up / FIGHT,
        "window": sum(windows) / len(windows) if windows else FIGHT,
        "pct_s": pct_s,
        "sword_units": pct_s * w.weapon_vs_sword,
        "vs_worldcutter": pct_s * w.weapon_vs_sword / REF_WORLDCUTTER_ADDITIVE,
        "per_ambush_throw": throw(w, True)[0],
    }


DARK_LEVELS = (30, 60, 100, 164, 300)
WORLDS = {
    "default": World(),
    "hit share 0.15": World(hit_frac=0.15),
    "hit share 0.6": World(hit_frac=0.6),
    "impale ignored": World(impale_factor=1.0),
    "no Engulf (crits only)": World(engulf=False),
    "crit 0.3, no Engulf": World(engulf=False, crit=0.3),
    "count clause does not add knives": World(count_feeds_knives=False),
    "Glory builds in Eclipse": World(glory_in_eclipse=True),
}


def table() -> list[tuple[str, float, dict[str, float]]]:
    return [(name, d, run(replace(w, dark_max=float(d)))) for name, w in WORLDS.items() for d in DARK_LEVELS]


def main() -> None:
    print("| world | max Darkness | per Eclipse throw | uptime | window s | %/s dagger | sword units/s | vs Worldcutter |")
    print("|---|---|---|---|---|---|---|---|")
    for name, d, r in table():
        print(f"| {name} | {d:.0f} | {r['per_ambush_throw']:,.0f}% | {r['uptime']:.0%} | {r['window']:.1f} | "
              f"{r['pct_s']:,.0f}% | {r['sword_units']:,.0f} | x{r['vs_worldcutter']:.2f} |")


if __name__ == "__main__":
    main()
