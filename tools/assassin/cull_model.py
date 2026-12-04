"""Assassin cull build: first-principles model (PoE2 1.0 leak text, 2026-12-04).

Three questions, each a closed-form model with the unknowns as parameters:
  1. Reaper's Touch (RT) economy: does rare/unique income cover normal/magic culls?
  2. Detonate Living clear: casts per rare when every normal/magic enemy is a bomb.
  3. Boss: what Opening Blow + Culling Strike vs Uniques is worth (bounded or not).
Sourced numbers are marked SRC; guesses are marked ASSUMED. Run: python tools/assassin/cull_model.py
"""
from __future__ import annotations

# SRC poe2db Monster_Power: base power ~1 (strong 2-3, weak 0.5); rarity x1/x2/x5; Unique = 20.
RARITY_MULT = {"normal": 1, "magic": 2, "rare": 5}
UNIQUE_POWER = 20


def rt_per_kill(rarity: str, base_power: float = 1.0, sources: int = 1, double_power: bool = False) -> float:
    """RT gained from one kill. sources: Assassin Reaper's Touch node (1) + Deathblow gloves (1).
    double_power: Redblade Banner 'Enemies in your Presence count as having double Power' (SRC poe2db)."""
    if rarity in ("normal", "magic"):
        return 0.0
    p = UNIQUE_POWER if rarity == "unique" else RARITY_MULT[rarity] * base_power
    return p * sources * (2 if double_power else 1)


def rt_coverage(trash_per_rare: float, rt_cost_per_trash: float = 1.0, **kw) -> float:
    """Fraction of normal/magic kills RT can pay for, steady state (ignores the one-off 20 at Killstreak 60)."""
    income = rt_per_kill("rare", **kw)
    return min(1.0, income / (trash_per_rare * rt_cost_per_trash))


def detonate_casts_per_rare(expl_frac: float, magic_life: float, rare_life: float, dmg_mult: float,
                            rare_own_hits: float = 0.0) -> float:
    """Detonate Living casts (each on a magic monster next to the rare) to kill the rare.
    expl_frac: explosion % of the detonated monster's max life (SRC 14.2% at gem L20, 19% at L34).
    Lives are relative to a normal monster (ASSUMED). dmg_mult: total spell/physical/area multiplier.
    Map 'more monster life' scales magic_life and rare_life alike, so it cancels: scale invariance."""
    per_cast = expl_frac * magic_life / rare_life * dmg_mult
    remaining = max(0.0, 1.0 - rare_own_hits)
    return remaining / per_cast


def cull_threshold(base: float, increased_pct: float) -> float:
    return base * (1 + increased_pct / 100)


def boss_speedup(cull: float, opening_window: float, opening_more: float) -> float:
    """Time-to-kill speedup vs no cull and no Opening Blow.
    ASSUMED Opening Blow semantics (undefined in all sources): hits on an enemy at or above
    (1 - opening_window) of max life deal opening_more x damage. Cull kills at or below `cull`."""
    o, c, m = opening_window, cull, opening_more
    if o + c >= 1:
        return 1.0 / ((1 - c) / m)
    return 1.0 / (o / m + (1 - o - c))


def main() -> None:
    print("1. RT per rare kill (base power 1) and trash coverage at 15 normal/magic per rare")
    for sources, dbl in [(1, False), (2, False), (1, True), (2, True)]:
        inc = rt_per_kill("rare", sources=sources, double_power=dbl)
        cov = rt_coverage(15, sources=sources, double_power=dbl)
        uni = rt_per_kill("unique", sources=sources, double_power=dbl)
        print(f"   sources={sources} double={dbl!s:5}: rare {inc:4.0f} RT, unique {uni:3.0f} RT, coverage {cov:4.0%}")

    print("\n2. Detonate Living casts per rare (magic life 2x normal, rare 5x normal: ASSUMED)")
    for frac in (0.142, 0.19):
        for mult in (2, 4, 8):
            n = detonate_casts_per_rare(frac, 2.0, 5.0, mult)
            print(f"   explosion {frac:.1%}, damage mult x{mult}: {n:4.1f} casts")

    print("\n3. Boss time-to-kill speedup (Unique base cull 5%: SRC pre-1.0 Mobalytics)")
    for inc in (100, 285):
        c = cull_threshold(0.05, inc)
        for o, m in [(0.0, 1.0), (0.1, 2.0), (0.15, 3.0), (0.3, 3.0)]:
            s = boss_speedup(c, o, m) * 1.15  # 15% more vs Unique (Reaper's Touch node)
            print(f"   cull {c:5.1%} (+{inc}%), Opening window {o:4.0%} x{m}: x{s:4.2f}")


if __name__ == "__main__":
    main()
