"""Echoing Strikes on Shadow Assault: the trigger route under additive cloning (docs/echo-shadow-assault.md).

Shade copies are assumed additive (1 + 0.5 afterimages + 0.5 Shades). Shadow Assault's Shade dashes are not copies:
its Final Strike "causing any other Shades you have to teleport to the target and repeat the dash", and the Shade
penalty "only applies to Skills you are also performing". So if each afterimage's Final Strike also sends the dashes,
dashes per empowered use = Shades x (1 + afterimages), at full damage.

Sourced (poe2db, fetched 2026-12-03):
- Shadow Assault (L13): 78%, 110% attack speed, dagger; "Strike rapidly three times, with the Final Strike creating a
  Shade that dashes through enemies, and causing any other Shades you have to teleport to the target and repeat the
  dash. When Ambushing, dash to target and immediately perform the Final Strike." Shade Dash 177%, 90% attack speed.
- Shades: default duration 6 s, "affected by modifiers to Skill Effect Duration"; default limit 3; penalty rule above.
- Echoing Strikes: requires a sword; Empower 10 s; "afterimages that use that same Strike in additional locations".
- Golem Hunger: 31-96 physical, 123% increased physical, 2.09 APS, 19% increased attack speed, +1 Shade Limit.
Assumed: L20 = 1.4x L13 numbers; rare 2H sword = sim_strikes convention (Ultra Greatsword 95.5 x 3); 0.5 s per swap.

Run: python -m pos_pipeline.sim_shadow_assault
"""
from __future__ import annotations

from dataclasses import dataclass

from . import sim_ascend as A
from . import sim_eclipse as E

L20 = 1.4
SA_PCT = 78 * L20
DASH_PCT = 177 * L20
W_SWORD = 95.5 * 3                       # rare 2H sword average (sim_strikes convention)
W_GOLEM = (31 + 96) / 2 * 2.23           # Golem Hunger average with its 123% increased physical
INC_AS = 0.5
SA_USES = 2.09 * 1.19 * 1.10 * (1 + INC_AS)     # Final-Strike-only uses per second under Eclipse (Ambush)
DASH_RATE = 2.09 * 1.19 * 0.90 * (1 + INC_AS)   # dashes per second one Shade can perform
SA_STRIKES = 2.09 * 1.19 * 1.10 * (1 + INC_AS)  # outside Eclipse: strikes per second, every third is a Final Strike
WC = A.WC_PCT
WC_USE = A.USE_TIME
SAND = A.SANDSTORM
SWAP = 0.5


@dataclass(frozen=True)
class W:
    afterimages: float = 14.0       # Deadeye max-Frenzy plan
    shades_sword: int = 5           # 3 + 2 tree; Golem Hunger's +1 lost on the sword set
    shades_dagger: int = 6          # Golem Hunger held
    echo_dash_penalty: float = 1.0  # 0.5 if "50% less damage with afterimages" also hits the dashes they order
    afterimages_order_dashes: bool = True   # the core test: do afterimage Final Strikes send every Shade to dash?
    crit: float = 0.7
    glory_per_dark: float = 1.0
    overflow_counts: bool = True
    echo_cd: float = A.ECHO_CD      # Infiltrator: 12.8 / 1.3


def empowered_sa(w: W, ambush: bool) -> dict[str, float]:
    """One empowered Shadow Assault Final Strike on the dagger set: % damage, crit-eligible hits."""
    s = w.shades_dagger
    mult = E.AMBUSH if ambush else 1.0
    strikes = SA_PCT * (1 + 0.5 * w.afterimages + (0.5 * s if ambush else 0))      # additive copies
    own = s * DASH_PCT
    ordered = (s * w.afterimages * DASH_PCT * w.echo_dash_penalty) if w.afterimages_order_dashes else 0.0
    hits = 1 + w.afterimages + (s if ambush else 0) + s + (s * w.afterimages if w.afterimages_order_dashes else 0)
    return {"pct": (strikes + own + ordered) * mult, "hits": hits}


def empowered_wc(w: W) -> float:
    """One empowered Worldcutter under Eclipse (additive): % damage."""
    s = w.shades_sword
    return (WC * (1 + 0.5 * w.afterimages + 0.5 * s) + SAND * (1 + 0.5 * s)) * E.AMBUSH


def per_use_table(w: W = W()) -> list[tuple[str, float]]:
    """(case, weapon units) for one empowered use inside Eclipse."""
    rows = [("Worldcutter, rare 2H sword", empowered_wc(w) * W_SWORD / 100)]
    for name, ww in [("Shadow Assault, afterimages order dashes, full damage", w),
                     ("Shadow Assault, afterimage-ordered dashes 50% less", W(**{**w.__dict__, "echo_dash_penalty": 0.5})),
                     ("Shadow Assault, afterimages don't order dashes", W(**{**w.__dict__, "afterimages_order_dashes": False}))]:
        rows.append((name, empowered_sa(ww, True)["pct"] * W_GOLEM / 100))
    return rows


def sustained(w: W, echo_target: str) -> dict[str, float]:
    """120 s boss fight. Inside Eclipse: Worldcutter (sword set). Outside: Shadow Assault (dagger set).
    echo_target: 'wc' = empowered Worldcutter inside Eclipse; 'sa' = empowered Shadow Assault at the start of each gap
    (Glory battery); 'none'."""
    t, glory, dark, ecl, ecl_t = 0.0, E.GLORY_COST, float(E.DARK_MAX), False, 0.0
    units, up, echo_ready, busy = 0.0, 0.0, 0.0, 0.0
    s_in, s_out = w.shades_sword, w.shades_dagger
    wc_pct = (WC + SAND) / WC_USE * (1 + 0.5 * s_in) * E.AMBUSH
    wc_hits = 9 / WC_USE * (1 + s_in)
    out_pct = SA_PCT * SA_STRIKES + s_out * DASH_PCT * min(SA_STRIKES / 3, DASH_RATE)
    out_hits = SA_STRIKES + s_out * min(SA_STRIKES / 3, DASH_RATE)
    dt = E.DT
    while t < E.FIGHT:
        if not ecl and glory >= E.GLORY_COST:
            ecl, ecl_t, glory, busy = True, 0.0, glory - E.GLORY_COST, SWAP
        if busy > 0:
            busy -= dt
            gain = 0.0
        elif ecl:
            gain = E.GRIM * wc_hits * w.crit * dt
            units += wc_pct * dt * W_SWORD / 100
            if echo_target in ("wc", "both") and t >= echo_ready:
                units += empowered_wc(w) * W_SWORD / 100 - WC * (1 + 0.5 * s_in) * E.AMBUSH * W_SWORD / 100
                gain += E.GRIM * w.afterimages * w.crit
                echo_ready = t + w.echo_cd
        else:
            gain = E.GRIM * out_hits * w.crit * dt
            units += out_pct * dt * W_GOLEM / 100
            if echo_target in ("sa", "both") and t >= echo_ready:
                e = empowered_sa(w, False)
                units += e["pct"] * W_GOLEM / 100
                gain += E.GRIM * e["hits"] * w.crit
                echo_ready = t + w.echo_cd
                busy = E.DT
        if ecl:
            dark = min(E.DARK_MAX, dark + gain)
            dark -= E.DRAIN0 * E.DRAIN_GROWTH ** (ecl_t - E.DRAIN_DELAY) * dt if ecl_t > E.DRAIN_DELAY else 0.0
            up += dt
            ecl_t += dt
            if dark <= 0:
                ecl, dark, busy = False, 0.0, SWAP
        else:
            room = E.DARK_MAX - dark
            glory += w.glory_per_dark * (gain if w.overflow_counts else min(gain, room))
            dark = min(E.DARK_MAX, dark + gain)
        t += dt
    return {"uptime": up / E.FIGHT, "units_per_s": units / E.FIGHT}


def report() -> str:
    out = ["**One empowered use inside Eclipse (weapon units = % x weapon average / 100)**", "",
           "| case | weapon units |", "|---|---|"]
    out += [f"| {n} | {v:,.0f} |" for n, v in per_use_table()]
    out += ["", "**120 s boss fight: Worldcutter inside Eclipse, Shadow Assault outside**", "",
            "| world | Echoing on | uptime | weapon units/s |", "|---|---|---|---|"]
    worlds = [("default", W()),
              ("afterimage dashes 50% less", W(echo_dash_penalty=0.5)),
              ("afterimages don't order dashes", W(afterimages_order_dashes=False)),
              ("0.5 Glory per Darkness", W(glory_per_dark=0.5)),
              ("Smith-level Frenzy (10 afterimages)", W(afterimages=10)),
              ("Infiltrator (8 afterimages, 9.8 s cooldown)", W(afterimages=8.1, echo_cd=A.ECHO_CD / 1.3))]
    for name, w in worlds:
        tgts = ("wc", "sa", "both", "none") if w.echo_cd < A.ECHO_CD else ("wc", "sa", "none")
        for k, tgt in enumerate(tgts):
            r = sustained(w, tgt)
            label = {"wc": "Worldcutter", "sa": "Shadow Assault in the gap", "both": "whichever comes first",
                     "none": "not used"}[tgt]
            out.append(f"| {name if k == 0 else ''} | {label} | {r['uptime']:.0%} | {r['units_per_s']:,.0f} |")
    return "\n".join(out)


if __name__ == "__main__":
    print(report())
