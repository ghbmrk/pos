"""Ako's bell turret at its limit vs the sword-unique engines (docs/ako-limit-vs-sword-uniques.md).

Tooltip arithmetic (poe2db 1.0, fetched 2026-11-30). Every engine is put in one unit: single-target damage per second
in "weapon units" = (% attack damage per second) x (the granting weapon's average listed damage) / 100. Generic scaling
(tree, gear, crit) is treated as equal across engines; that favours Ako's (physical, crits) slightly over Oro's (fire,
no physical) and is flagged in the doc.

Run: python -m pos_pipeline.sim_compare
"""
from __future__ import annotations

from dataclasses import dataclass, replace

from . import sim_bells as B

# Weapon average listed damage (poe2db unique pages)
W_ORO = (248 + 384) / 2            # Oro's Sacrifice, 2H sword, fire only
W_ELYSIUM = (46 + 77) / 2          # Elysium, 1H sword (grants Siege of Sands)
W_BENEVOLENCE = (40 + 54) / 2 + (144 + 295) / 2   # Benevolence, 1H sword (grants Tear Through Reality)
W_AKO = (92 + 154) / 2             # Ako's Answer, 2H quarterstaff

SHADE_LESS = 0.5
ECHO_LESS = 0.5
MOUNTAIN = 1.15                    # Martial Artist Way of the Mountain: 15% more, attacks and ascendancy attacks


@dataclass(frozen=True)
class Layers:
    shades: int = 4                # Golem Hunger dagger set, Shadow Assault teleports them onto the boss
    frenzy: int = 8                # Smith of Kitava baseline: no Thrilling Chase, so A = 2 + Frenzy
    echo_whole_use: bool = True    # afterimages replay the whole use (False: first strike only)
    shade_product: bool = True     # Shade portions are also empowered (False: additive)
    inc_attack_speed: float = 0.5


def echo_factor(l: Layers, strikes: int = 1) -> float:
    a = 2 + l.frenzy
    if l.echo_whole_use:
        return 1 + ECHO_LESS * a
    return 1 + ECHO_LESS * a / strikes        # only the first of `strikes` strikes is replayed


def shade_factor(l: Layers) -> float:
    return 1 + SHADE_LESS * l.shades


# --- Infernal Step (Oro's Sacrifice) -------------------------------------------------------------------------------
def infernal_step(l: Layers, flames: int = 10, uptime: float = 1.0) -> float:
    """% attack damage per second during sustained use. Text: 227%, 2 + 3/flame strikes, 15% more per flame,
    Oro's 12% of damage as extra fire per flame, 49% attack speed, additional strikes 113% more attack speed."""
    strikes = 2 + 3 * flames
    per = 2.27 * (1 + 0.15 * flames) * (1 + 0.12 * flames)
    aps = 1.51 * (1 + l.inc_attack_speed)
    t = 1 / (aps * 0.49) + (strikes - 1) / (aps * 0.49 * 2.13)
    echo = echo_factor(l, strikes)
    copies = echo * shade_factor(l) if l.shade_product else echo + SHADE_LESS * l.shades
    return strikes * per * copies / t * uptime * 100


# --- Siege of Sands (Elysium) -------------------------------------------------------------------------------------
def siege_of_sands(l: Layers, mirages: int = 9, uhtred_skills: int = 10, uhtred: bool = True) -> float:
    """Channelling, not a Strike: Echoing Strikes does not apply. 468% dash + mirages x 974%, 5 s cooldown.
    Uhtred's Constellation: +2 uses, 50% less cooldown speed, 8% more per distinct cooldown skill in 8 s."""
    use = 4.68 + mirages * 9.74
    if uhtred:
        rate = 3 / 10.0
        more = 1 + 0.08 * uhtred_skills
    else:
        rate, more = 1 / 5.0, 1.0
    return use * rate * more * shade_factor(l) * 100


# --- Tear Through Reality (Benevolence) ---------------------------------------------------------------------------
def tear_through_reality(l: Layers, chaos_ignites: bool = True) -> float:
    """Not a Strike. Dash 572% (+100% as fire) on a 4 s cooldown; tear 974% "ignites as though Hitting" for 7 s.
    PoE2 ignite ~20% of the hit's damage per second; Benevolence 212% increased ignite magnitude; only the strongest
    ignite counts, so Shade tears add nothing. The tear is all chaos: it ignites only if Chaos Incarnate allows it."""
    dash = 5.72 * 2 / 4.0 * shade_factor(l)
    ignite = 0.2 * 9.74 * 3.12 if chaos_ignites else 0.0
    return (dash + ignite) * 100


# --- Ako's bell turret --------------------------------------------------------------------------------------------
def ako(t: B.Turret, mountain: bool = True) -> float:
    return B.dps(t)["total"] * (MOUNTAIN if mountain else 1.0) * 100


def squire_ako(squire_scale: float = 0.5, shades: int = 0) -> float:
    """Knight player + Squire, each wielding Ako's Answer and dropping Tempest Bells (no Hollow Focus: that is a
    Martial Artist skill). Bells per actor 3 + 2 (Ako's); Overabundance II not used because 6 bells x 3.6 s would need
    ~6.7 Combo hits/s without Martial Adept. Each bell saturates at 3.33 shockwaves/s (0.3 s cooldown), which two
    independent hitters reach easily. squire_scale = Squire damage relative to the player (companion scaling unknown)."""
    bells = B.TB_LIMIT + B.AKO_LIMIT
    per_actor = bells / B.TB_CD * B.TB_SHOCK + bells / B.TB_DURATION * 4.08 + 1.5 * 3.5   # shockwaves + impacts + strike
    player = per_actor + 1.5 * 3.5 * SHADE_LESS * shades
    return (player + squire_scale * per_actor) * 100


AKO_LIMIT = B.Turret(events=10, coverage=1.0, shade_coverage=1.0, shades=4, uses=6.7)
AKO_REALISTIC = B.Turret(shades=4)


def rows() -> list[tuple[str, str, float, float]]:
    """(engine, case, %/s, weapon average)."""
    hold, fail = Layers(), Layers(echo_whole_use=False, shade_product=False)
    return [
        ("Infernal Step (Oro's)", "all tests pass, 10 flames", infernal_step(hold), W_ORO),
        ("Infernal Step (Oro's)", "same, 60% uptime under mechanics", infernal_step(hold, uptime=0.6), W_ORO),
        ("Infernal Step (Oro's)", "replay first strike only, Shades additive", infernal_step(fail), W_ORO),
        ("Infernal Step (Oro's)", "same, 5 flames cap, 60% uptime", infernal_step(fail, flames=5, uptime=0.6), W_ORO),
        ("Ako's bells (Martial Artist)", "limit: 10 events/s, full coverage, 4 Shades", ako(AKO_LIMIT), W_AKO),
        ("Ako's bells (Martial Artist)", "realistic: 5.25 events/s, 4 Shades same instant", ako(AKO_REALISTIC), W_AKO),
        ("Ako's bells (Martial Artist)", "Shade hits pop bells", ako(replace(AKO_REALISTIC, copies_pop_bells=True)), W_AKO),
        ("Ako's + Squire (Knight)", "Squire at 0.5x player, Tempest Bells only", squire_ako(), W_AKO),
        ("Ako's + Squire (Knight)", "Squire at 1x player, 4 Shades", squire_ako(1.0, 4), W_AKO),
        ("Siege of Sands (Elysium)", "9 mirages, Uhtred x1.8, 4 Shades", siege_of_sands(hold), W_ELYSIUM),
        ("Siege of Sands (Elysium)", "1 mirage, no Uhtred", siege_of_sands(hold, mirages=1, uhtred=False), W_ELYSIUM),
        ("Tear Through Reality (Benevolence)", "tear ignites (Chaos Incarnate)", tear_through_reality(hold), W_BENEVOLENCE),
        ("Tear Through Reality (Benevolence)", "tear does not ignite", tear_through_reality(hold, False), W_BENEVOLENCE),
    ]


def report() -> str:
    out = ["| engine | case | % attack dmg/s | weapon avg | weapon units/s |", "|---|---|---|---|---|"]
    for eng, case, pct, w in rows():
        out.append(f"| {eng} | {case} | {pct:,.0f}% | {w:.0f} | {pct * w / 100:,.0f} |")
    return "\n".join(out)


if __name__ == "__main__":
    print(report())
