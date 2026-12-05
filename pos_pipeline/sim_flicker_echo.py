"""Deadeye Echoing Strikes x Flicker Strike timeline (docs/echoing-x-flicker.md, "In practice").

Expected-value time-step model of one fight. Owner assumptions (2026-12-04): afterimages are perfect copies of the
whole Flicker use; crit chance is gone from the tree (crit damage stays); Called Shots + Sniper's Mark and Blood Rage
supply Frenzy. Units: damage in Flicker strike-equivalents (one strike = 1.0 before Rage).

Sourced (poe2db 1.0, fetched 2026-12-04): Echoing 12.8 s cd, 0.8 s cast, 10 s Empower, 2 + 1 afterimage per Frenzy,
50% less; Flicker 2 extra strikes per Power, 285% more attack speed on them, 50% of base attack speed; Heightened
Charges 20% doubled; Perpetual Charge 25% keep; Flicker quality 20% keep; Thrilling Chase 50% doubled; Avidity 50%
extra Frenzy; Serpent's Egg extra charge per gain; Charge Profusion II 30% extra + 15% random type; Blood Rage 8.7 s cd,
5% Surpassing chance per Rage; Sniper's Mark 6 s cd; Lingering Illusion 28-76% extra Remnant.
Assumed (inference, tune here): swap time, base attack speed, Rage per hit, illusion kill rate, CDR, filler rate.

Run: python -m pos_pipeline.sim_flicker_echo
"""
from __future__ import annotations

from dataclasses import dataclass, replace

DT = 0.05


@dataclass(frozen=True)
class Setup:
    mode: str = "boss"                 # "boss" or "map"
    echo: bool = True                  # False = same build without Echoing (baseline)
    policy: str = "hold"               # "hold": save Power for the echoed use; "greedy": Flicker whenever charged
    blood_rage_last: bool = True       # cast Blood Rage after the echoed Flicker (keeps Rage for the big hit)
    max_f: int = 8
    max_p: int = 7
    one_with_storm: int = 1            # counted extra Power on quarterstaff skills
    max_rage: int = 30
    cdr: float = 0.35                  # increased Cooldown Recovery Rate on Echoing
    swap_s: float = 0.25               # per weapon swap (assumed)
    staff_aps: float = 1.96            # staff attacks/s after increases (assumed); Flicker first strike at 50%
    rage_per_hit: float = 1.0          # needs a Rage-on-melee-hit source (assumed)
    illusion_every_s: float = 3.0      # dodge rolls on a boss
    illusion_kill: float = 0.5         # chance the boss destroys the copy
    map_power_per_s: float = 2.0       # Power income in maps (illusions + packs), assumed
    filler_per_s: float = 0.8          # strike-equivalents/s of a filler attack while holding Power
    fight_s: float = 120.0

    # derived constants
    @property
    def gain_mult(self) -> float:      # one Frenzy gain event: base + Serpent's Egg + Avidity
        return 1.0 + 1.0 + 0.5

    @property
    def power_gain_mult(self) -> float:  # one Power gain event: base + Egg + Thirst for Power 25% + Lust for Power 10%
        return 1.0 + 1.0 + 0.25 + 0.10


PROFUSION = 1.0 + 0.30 + 0.15 / 3      # extra charge of the same type (random third of 15%)
HEIGHTENED = 1.2
THRILLING_PLUS_HEIGHTENED = 1.0 + (1 - 0.5 * 0.8)   # doubled with prob 60% -> 1.6 afterimages per Frenzy
KEEP_PER_CHARGE = 0.8 * 0.75                         # expected fraction of Power removed per use


def flicker_strikes(p: float, s: Setup) -> float:
    counted = p + (s.one_with_storm if p >= 1 else 0)
    return 1.0 + 2.0 * HEIGHTENED * counted


def echo_factor(f: float) -> float:
    return 1.0 + 0.5 * (2.0 + THRILLING_PLUS_HEIGHTENED * f)


def run(s: Setup) -> dict:
    t = 0.0
    f, p, rage = float(s.max_f), float(s.max_p), float(s.max_rage)
    busy = 0.0                         # player locked in an action until this time
    echo_cd = 0.0
    empowered_f = None                 # Frenzy consumed by the pending Empower, if any
    empower_left = 0.0
    br_cd = 0.0
    mark_cd = 0.0
    illusion_cd = s.illusion_every_s
    dmg = echo_dmg = 0.0
    downtime = 0.0
    echoes = flickers = 0
    first_cycle = True
    cd_full = 12.8 / (1.0 + s.cdr)
    first_strike_s = 1.0 / (0.5 * s.staff_aps)
    extra_strike_s = 1.0 / (0.5 * s.staff_aps * 3.85)

    def add_frenzy(n_events: float) -> None:
        nonlocal f
        f = min(float(s.max_f), f + n_events * PROFUSION * s.gain_mult)

    def add_power(n_events: float) -> None:
        nonlocal p
        p = min(float(s.max_p), p + n_events * s.power_gain_mult)

    def cast_blood_rage() -> None:
        nonlocal rage, br_cd, busy, downtime
        events = rage * 0.05            # Surpassing chance: 150% at 30 Rage = 1.5 expected charges
        rage = 0.0
        add_frenzy(events)
        br_cd = 8.7
        busy = max(busy, t) + 0.3       # assumed short cast, queued after the current action
        downtime += 0.3

    while t < s.fight_s:
        # passive income
        if s.mode == "boss":
            mark_cd -= DT
            if mark_cd <= 0:
                add_frenzy(1.0)
                mark_cd = 6.0
            illusion_cd -= DT
            if illusion_cd <= 0:
                add_power(s.illusion_kill * 1.76)
                illusion_cd = s.illusion_every_s
        else:
            f = float(s.max_f)
            add_power(s.map_power_per_s * DT / s.power_gain_mult)
        echo_cd -= DT
        br_cd -= DT
        if empowered_f is not None:
            empower_left -= DT
            if empower_left <= 0:
                empowered_f = None

        if t >= busy:
            if s.echo and echo_cd <= 0 and empowered_f is None:
                if first_cycle and br_cd <= 0 and s.blood_rage_last:
                    cast_blood_rage()
                    first_cycle = False
                elif not s.blood_rage_last and br_cd <= 0:
                    cast_blood_rage()
                else:
                    empowered_f = f
                    f = 0.0
                    empower_left = 10.0
                    echo_cd = cd_full
                    busy = t + 0.8 + 2 * s.swap_s
                    downtime += 0.8 + 2 * s.swap_s
                    first_cycle = False
            elif empowered_f is not None and (p >= s.max_p - 1e-9 or empower_left < 1.5):
                strikes = flicker_strikes(p, s)
                hit = strikes * echo_factor(empowered_f) * (1.0 + 0.01 * rage)
                dmg += hit
                echo_dmg += hit
                echoes += 1
                flickers += 1
                rage = min(float(s.max_rage), rage + strikes * s.rage_per_hit)
                p -= KEEP_PER_CHARGE * p
                busy = t + first_strike_s + (strikes - 1) * extra_strike_s
                empowered_f = None
                if s.blood_rage_last and br_cd <= 0:
                    cast_blood_rage()
            elif s.blood_rage_last and br_cd <= 0 and empowered_f is None and not first_cycle \
                    and f < s.max_f and rage >= s.max_rage - 1e-9 and (echo_cd > 3.0 or not s.echo):
                cast_blood_rage()
            else:
                hold = s.echo and s.policy == "hold" and s.mode == "boss"
                if hold and empowered_f is None:
                    dmg += s.filler_per_s * DT
                    rage = min(float(s.max_rage), rage + s.rage_per_hit * DT * 1.5)
                elif empowered_f is None:
                    strikes = flicker_strikes(p, s)
                    dmg += strikes * (1.0 + 0.01 * rage)
                    flickers += 1
                    rage = min(float(s.max_rage), rage + strikes * s.rage_per_hit)
                    p -= KEEP_PER_CHARGE * p
                    busy = t + first_strike_s + (strikes - 1) * extra_strike_s
        t += DT

    return {
        "dps": dmg / s.fight_s,
        "echo_share": echo_dmg / dmg if dmg else 0.0,
        "echoes": echoes,
        "flickers": flickers,
        "downtime_share": downtime / s.fight_s,
    }


def table() -> list[tuple[str, dict]]:
    boss_base = Setup(mode="boss", echo=False, policy="greedy")
    map_base = Setup(mode="map", echo=False, policy="greedy")
    rows = [
        ("boss, no Echoing (baseline)", run(boss_base)),
        ("boss, Echoing, greedy Flicker", run(Setup(mode="boss", policy="greedy"))),
        ("boss, Echoing, hold Power", run(Setup(mode="boss", policy="hold"))),
        ("boss, hold, Blood Rage first", run(Setup(mode="boss", policy="hold", blood_rage_last=False))),
        ("boss, hold, swap 0.6 s", run(Setup(mode="boss", policy="hold", swap_s=0.6))),
        ("boss, hold, illusions rarely killed", run(Setup(mode="boss", policy="hold", illusion_kill=0.2))),
        ("map, no Echoing (baseline)", run(map_base)),
        ("map, Echoing", run(Setup(mode="map", policy="greedy"))),
    ]
    return rows


def main() -> None:
    rows = table()
    base = {"boss": rows[0][1]["dps"], "map": rows[6][1]["dps"]}
    print(f"{'case':40s} {'dps':>7s} {'x base':>7s} {'echo%':>6s} {'down%':>6s} {'uses':>5s}")
    for name, r in rows:
        b = base["map" if name.startswith("map") else "boss"]
        print(f"{name:40s} {r['dps']:7.2f} {r['dps'] / b:7.2f} {100 * r['echo_share']:6.0f} "
              f"{100 * r['downtime_share']:6.0f} {r['flickers']:5d}")


if __name__ == "__main__":
    main()
