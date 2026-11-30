"""Ako's Answer bell turret x Shades / afterimages (docs/ako-bells-x-copies.md).

Tooltip arithmetic (poe2db 1.0, fetched 2026-11-30). Units: % attack damage per second, before generic scaling.
The point of the model is the shape: a bell turns hit *events* into shockwaves only up to its shockwave cooldown,
so copies that land in the same instant as your hit add no shockwaves.

Run: python -m pos_pipeline.sim_bells
"""
from __future__ import annotations

import math
from dataclasses import dataclass, replace

# Hollow Focus (Martial Artist), L20
HF_LIMIT = 3
HF_SPAWN_S = 2.05          # "A bell appears every 2.05 seconds"
HF_DURATION = 21.0         # "Bell duration is 21 seconds"
HF_SHOCK = 2.37            # "Shockwave Attack Damage: 237%"
HF_CD = 0.1                # hidden "bell shockwave cooldown ms [100]"
# Tempest Bell, L20
TB_LIMIT = 3
TB_DURATION = 6.0
TB_SHOCK = 1.19            # "Shockwave Attack Damage: 119%"
TB_CD = 0.3                # "Shockwave can be triggered once every 0.3 s"
# Hollow Resonance (bell on your back, triggered by your crits): 0.5 s cooldown, 3 uses, 187%
HR_RATE = 2.0
HR_HIT = 1.87
AKO_LIMIT = 2              # "Skills which create Bells have +2 to Limit"
OVERABUNDANCE_II = (1, 0.6)  # +1 Limit, 40% less Skill Effect Duration
SHADE_LESS = 0.5
GRIM_BARGAIN = 5           # "Gain 5 Darkness on Critical Hit"; hits against Hollow bells are always crits
ECLIPSE_FREE_S = 4.0       # "After the first 4 seconds, drains 6 Darkness per second, increasing by 40% each second"
ECLIPSE_DRAIN, ECLIPSE_GROWTH = 6.0, 1.4


@dataclass(frozen=True)
class Turret:
    ako: bool = True                  # bells persist: Ako hits don't count toward the 1-hit / 10-hit counters
    overabundance: bool = True        # Overabundance II on Hollow Focus and Tempest Bell
    tempest: bool = True              # keep Tempest Bells up as well
    per_bell_cd: bool = True          # False = one shockwave cooldown shared by all bells of the skill
    events: float = 5.25              # own distinct-time hit events per s (Tempest Flurry: 3.5 uses x 1.5 hits)
    coverage: float = 0.7             # share of bells your hit area reaches
    strike: float = 1.5               # % attack damage of one own use, averaged over the Flurry cycle
    uses: float = 3.5                 # own uses per s
    shades: int = 0                   # Shades copying under Eclipse (dagger second set)
    shade_coverage: float = 0.9       # Shades standing round the boss reach more bells
    copies_distinct: bool = False     # True if Shade portions land at a separate instant (adds events)
    copies_pop_bells: bool = False    # True if Shade hits are not "with this weapon": each one counts and pops HF bells
    glory_gap_s: float = 1.75         # Eclipse recast (0.75 s) + Glory rebuild, guess
    tb_placements: float = 1.0        # Tempest Bells dropped per s when they pop (0.5 s cooldown, 4 Combo), guess


def bells(t: Turret) -> tuple[float, float]:
    extra, dur = OVERABUNDANCE_II if t.overabundance else (0, 1.0)
    lim = AKO_LIMIT if t.ako else 0
    hf = min(HF_LIMIT + lim + extra, HF_DURATION * dur / HF_SPAWN_S)
    tb = (TB_LIMIT + lim + extra) if t.tempest else 0
    return hf, tb


def eclipse_uptime(t: Turret) -> float:
    if not t.shades:
        return 0.0
    hf, _ = bells(t)
    if t.copies_pop_bells or not t.ako:
        crits = t.events * (1 + t.shades) * 0.4                # bells gone: boss crits only (40% crit chance guess)
    else:
        crits = t.events * hf * t.coverage * (1 + t.shades)   # every portion hitting a bell crits
    income = GRIM_BARGAIN * crits
    tail = math.log(max(income / ECLIPSE_DRAIN, 1.0), ECLIPSE_GROWTH)
    dur = ECLIPSE_FREE_S + tail + 1.0                           # +~1 s to drain the bank once drain > income
    return dur / (dur + t.glory_gap_s)


def shockwaves(t: Turret) -> tuple[float, float]:
    """Hollow and Tempest shockwaves per second."""
    hf, tb = bells(t)
    u = eclipse_uptime(t)
    cov = t.coverage + (t.shade_coverage - t.coverage) * u if t.shades else t.coverage
    ev = t.events * (1 + (t.shades * u if t.copies_distinct else 0))
    if not t.ako or (t.shades and t.copies_pop_bells):
        # Hollow bells pop on their first hit: one shockwave per spawn. Tempest Bells pop after 10 counted hits,
        # so their output is placements x 10 shockwaves.
        return 1 / HF_SPAWN_S, (t.tb_placements * 10 if t.tempest else 0.0)
    cap_h, cap_t = 1 / HF_CD, 1 / TB_CD
    if t.per_bell_cd:
        return hf * cov * min(ev, cap_h), tb * cov * min(ev, cap_t)
    return min(ev, cap_h), min(ev, cap_t) if tb else 0.0


def dps(t: Turret) -> dict[str, float]:
    h, tb = shockwaves(t)
    u = eclipse_uptime(t)
    strike = t.strike * t.uses * (1 + SHADE_LESS * t.shades * u)
    out = {"strike": strike, "hollow": h * HF_SHOCK, "tempest": tb * TB_SHOCK, "resonance": HR_RATE * HR_HIT}
    out["total"] = sum(out.values())
    out["uptime"] = u
    return out


def rows() -> list[tuple[str, Turret]]:
    t = Turret()
    return [
        ("No Ako's (bells pop on 1 hit)", replace(t, ako=False, overabundance=False)),
        ("Ako's, 3+2 bells", replace(t, overabundance=False)),
        ("Ako's + Overabundance II, 6 bells", t),
        ("  events at cap (10/s)", replace(t, events=10)),
        ("  shared cooldown (not per bell)", replace(t, per_bell_cd=False)),
        ("+3 Shades, simultaneous copies", replace(t, shades=3)),
        ("+3 Shades, copies at a separate instant", replace(t, shades=3, copies_distinct=True)),
        ("+3 Shades whose hits pop bells", replace(t, shades=3, copies_pop_bells=True)),
    ]


def report() -> str:
    out = ["| case | strike | Hollow shockwaves | Tempest shockwaves | total %/s | Eclipse uptime |",
           "|---|---|---|---|---|---|"]
    for name, t in rows():
        d = dps(t)
        out.append(f"| {name} | {d['strike'] * 100:,.0f}% | {d['hollow'] * 100:,.0f}% | {d['tempest'] * 100:,.0f}% | "
                   f"{d['total'] * 100:,.0f}% | {d['uptime']:.0%} |")
    return "\n".join(out)


if __name__ == "__main__":
    print(report())
