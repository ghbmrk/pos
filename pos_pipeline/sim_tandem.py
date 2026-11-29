"""Echoing Strikes afterimages x Shades on one skill use (docs/afterimages-x-shades.md).

Tooltip arithmetic (poe2db 1.0). Units: % attack damage of one skill use, before generic scaling. The weapon factor
converts a dagger use into 2H-sword units so the two routes compare on one scale.

Run: python -m pos_pipeline.sim_tandem
"""
from __future__ import annotations

from dataclasses import dataclass, replace

from .sim_single_hit import Case, host_hit

ECHO_LESS = 0.5          # "50% less damage with Afterimages"
SHADE_LESS = 0.5         # "their portion deals 50% less damage" (only for skills you also perform)
SHADE_LIMIT = 3          # "You have a default Shade Limit of 3"
GOLEM_HUNGER = 1         # "+1 to Shade Limit"
L13_TO_L20 = 1.405       # as sim_single_hit
SA_FINAL = 0.78 * L13_TO_L20   # Shadow Assault attack damage (Ambush: straight to the Final Strike)
SA_DASH = 1.77 * L13_TO_L20    # Shade Dash attack damage, performed by Shades only (no 50% penalty by the keyword)
DAGGER_VS_SWORD = 0.45   # Golem Hunger base vs a good 2H sword (estimate)


@dataclass(frozen=True)
class Tandem:
    frenzy: int = 8
    deadeye: bool = True             # Thrilling Chase: x1.5 afterimages per charge (assumed to apply)
    shades: int = SHADE_LIMIT + GOLEM_HUNGER
    shades_get_afterimages: bool = True   # Shade portion is "otherwise identical ... part of the same Skill use"
    stage_rule: str = "sum"
    # Shadow Assault route
    afterimage_triggers_dash: bool = True  # each afterimage's Final Strike sends every Shade to dash again
    shade_copy_triggers_dash: bool = False  # a Shade's copied Final Strike also sends the other Shades
    dash_less_from_afterimage: float = 0.5  # dashes sent by an afterimage carry its 50% less (unknown)


def afterimages(t: Tandem) -> float:
    return 2 + t.frenzy * (1.5 if t.deadeye else 1.0)


def portions(t: Tandem) -> float:
    """Copies of one use, in units of your own portion."""
    a = 1 + ECHO_LESS * afterimages(t)
    s = 1 + SHADE_LESS * t.shades
    return a * s if t.shades_get_afterimages else a + SHADE_LESS * t.shades


def worldcutter(t: Tandem) -> float:
    hit, _ = host_hit(Case(stage_rule=t.stage_rule))
    return hit * portions(t)


def shadow_assault(t: Tandem) -> float:
    own = SA_FINAL * portions(t)
    a = afterimages(t)
    senders = 1 + (a * t.dash_less_from_afterimage if t.afterimage_triggers_dash else 0)
    if t.shade_copy_triggers_dash:
        senders *= 1 + t.shades   # each Shade's copied Final Strike also sends the Shades (upper bound: all S, full damage)
    dashes = senders * t.shades * SA_DASH
    return (own + dashes) * DAGGER_VS_SWORD


def marginal(t: Tandem) -> tuple[float, float]:
    """Gain from +1 max Frenzy and from +1 Shade, as multipliers on the Worldcutter use."""
    base = worldcutter(t)
    return worldcutter(replace(t, frenzy=t.frenzy + 1)) / base, worldcutter(replace(t, shades=t.shades + 1)) / base


def rows() -> list[tuple[str, Tandem]]:
    t = Tandem()
    return [
        ("Echo only (no Shades)", replace(t, shades=0)),
        ("Shades copy the plain strike (additive)", replace(t, shades_get_afterimages=False)),
        ("Shades copy the empowered use (product)", t),
        ("  stages multiply", replace(t, stage_rule="product")),
        ("  +4 max Frenzy (F=12)", replace(t, frenzy=12)),
        ("  3 Shades (Golem Hunger lost on swap)", replace(t, shades=3)),
        ("  6 Shades (2 more limit, unknown source)", replace(t, shades=6)),
    ]


def report() -> str:
    out = ["| case | afterimages | Shades | copies of one use | Worldcutter use | Shadow Assault use |", "|---|---|---|---|---|---|"]
    for name, t in rows():
        out.append(f"| {name} | {afterimages(t):.0f} | {t.shades} | x{portions(t):.1f} | {worldcutter(t) * 100:,.0f}% | "
                   f"{shadow_assault(t) * 100:,.0f}% |")
    f, s = marginal(Tandem())
    out.append("")
    out.append(f"Marginal gain at F=8, 4 Shades: +1 max Frenzy x{f:.3f}, +1 Shade x{s:.3f}.")
    sa = Tandem(shade_copy_triggers_dash=True, dash_less_from_afterimage=1.0)
    out.append(f"Shadow Assault if every copy re-sends the Shades at full damage: {shadow_assault(sa) * 100:,.0f}% (sword units).")
    return "\n".join(out)


if __name__ == "__main__":
    print(report())
