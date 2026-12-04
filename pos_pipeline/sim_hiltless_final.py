"""Final-shape double-Hiltless Worldcutter: life budget, engine ratio, absolute DPS ladder, defence checks.

docs/build-hiltless-final.md. Builds on pos_pipeline.sim_hiltless (two Hiltless via Giant's Blood, Worldcutter as the
Blood-Soaked consumer under the owner's support assumption, Atziri's Acuity / Vaal Pact, additive cloning).
Tooltip arithmetic, untested 1.0 content. Every GUESS is a switch.

Sourced (fetched 2026-12-04):
- Giant's Blood (poe2db): "Triple Attribute requirements of Martial Weapons", "Inherent Life granted by Strength is
  halved". PoB-PoE2 CalcPerform.lua: Strength gives 2 life per point, 1 with HalvesLifeFromStrength.
- PoB-PoE2 Data/Misc.lua: life_per_level 12. Tree 0.5 (TreeData/0_5): 61 "% increased maximum Life" lines worth 625%
  in total across the whole tree, life notables are 3% each.
- Arbiter of Ash Forward Blast: "around 3.5k including the Ignite" at 85% fire resistance; guide wants "3.5-4k spare
  EHP, ideally 6k or more" (mobalytics.gg/poe-2/guides/arbiter-of-ash, updated 2026-10-29; author measurement).
- Meta anchor: an off-meta 0.3 Crossbow Deadeye claims "20M+ DPS melting maxed out pinnacle bosses"
  (mobalytics.gg/poe-2/profile/siahz/builds/siahz-s-20m-dps-off-meta-crossbow-deadeye; author claim, PoB figure).

Run: python -m pos_pipeline.sim_hiltless_final
"""
from __future__ import annotations

from dataclasses import replace

from pos_pipeline.sim_hiltless import World, run

# Rare-sword Worldcutter plan, Deadeye max-Frenzy (docs/ascendancy-worldcutter.md), % attack damage per second
PLAN_WITH_SHADES = 15_876
PLAN_NO_SHADES = 4_536
SUPPORT_SLOT = 0.8            # GUESS: the assumed Blood-Soaked support displaces a damage support
UPTIME = 0.75                 # data/benchmarks.yaml ASSUMPTION
UBER_LIFE = 22_000_000        # community figure (docs/worldcutter-one-shot.md)
META_DPS = 20_000_000         # author claim, off-meta 0.3 Deadeye (module docstring)
# GUESS: damage of one 100% attack hit with full gear (weapon x increases x supports x crit). The one-shot doc judged
# mirror-tier 2H melee at 10k-30k per 100%; "good" is the sim_hiltless default (370 x 12).
PER_100 = {"good gear (4.4k per 100%)": 4_440, "mirror tier (20k per 100%)": 20_000}

WC = dict(inc_as=-0.66, skill_pct=2060.0, copies=2)
MODES = {"reset on consume": dict(mode="reset"), "decay tau 4 s": dict(mode="tau"),
         "no decay, 60 s average": dict(mode="none"),
         # owner 2026-12-04: "Assume it works like bleeding but on player" (5 s base bleed duration)
         "bleed-like, each payment lasts 5 s": dict(mode="window"),
         "bleed-like, refreshed total, 20 s phase": dict(mode="refresh", fight=20.0),
         "bleed-like, refreshed total, 60 s": dict(mode="refresh")}


def life_budget(level: int = 95, strength: int = 250, gear_flat: int = 1_030, atziri: int = 150,
                tree_inc: float = 0.8) -> float:
    """Maximum life. gear_flat GUESS: amulet 100, rings 2x80, belt 150, helmet 150, body 200, boots 120, jewels 150."""
    base = 16 + 12 * level            # PoB: life_per_level x Level, base 16
    flat = base + strength * 1 + gear_flat + atziri    # Giant's Blood halves Strength life (2 -> 1)
    return flat * (1 + tree_inc)


def ratio(life: float, mode: str, **kw) -> tuple[float, dict]:
    w = World(life=life, **WC, **MODES[mode], **kw)
    r = run(w)
    return r["sword_units"] / run(replace(w, weapon="rare"))["sword_units"], r


def main() -> None:
    print("Life budget (level 95, 250 Str, Giant's Blood):")
    for inc in (0.6, 0.8, 1.2):
        print(f"  tree +{inc:.0%} life: {life_budget(tree_inc=inc):,.0f}")
    print()
    print("| life | case | x vs rare Worldcutter | min / avg life | " +
          " | ".join(f"DPS, {k}" for k in PER_100) + " | uber kill s (mirror) | vs 20M claim (mirror) |")
    print("|---|---|---|---|" + "---|" * len(PER_100) + "---|---|")
    for life in (5_000.0, 6_500.0, 8_000.0):
        for mode in MODES:
            x, r = ratio(life, mode)
            pct = PLAN_WITH_SHADES * x * SUPPORT_SLOT
            dps = {k: pct / 100 * d for k, d in PER_100.items()}
            mirror = dps["mirror tier (20k per 100%)"]
            print(f"| {life:,.0f} | {mode} | x{x:.1f} | {r['min_life']:.0%} / {r['avg_life']:.0%} | " +
                  " | ".join(f"{v / 1e6:,.1f}M" for v in dps.values()) +
                  f" | {UBER_LIFE / (mirror * UPTIME):.1f} | x{mirror / META_DPS:.1f} |")
    print()
    print("Rare-sword plan (no Hiltless), for scale: " + ", ".join(
        f"{k}: {PLAN_WITH_SHADES / 100 * d / 1e6:.1f}M" for k, d in PER_100.items()))
    print("No Shades (Eclipse/Shade copies fail at 1.0), 6,500 life, tau 4: " + ", ".join(
        f"{k}: {PLAN_NO_SHADES * ratio(6_500.0, 'decay tau 4 s')[0] * SUPPORT_SLOT / 100 * d / 1e6:.1f}M"
        for k, d in PER_100.items()))
    print()
    print("Afterimages needed to sustain (6,500 life, tau 4):")
    for a in (0, 2, 4, 6, 9, 12):
        _, r = ratio(6_500.0, "decay tau 4 s", afterimages=a)
        print(f"  A={a}: uses/s {r['uses_s']:.2f}, min life {r['min_life']:.0%}, avg {r['avg_life']:.0%}")
    print()
    print("Forward Blast (3.5k at 85% fire res) vs worst-case pool (life x 84%):")
    for res in (75, 80, 85):
        blast = 3_500 * (100 - res) / 15
        for life in (5_000, 6_500):
            print(f"  fire res {res}%: blast {blast:,.0f}, life {life:,}: pool {life * 0.84:,.0f} "
                  f"-> {'survives' if life * 0.84 > blast else 'DIES'}")


if __name__ == "__main__":
    main()
