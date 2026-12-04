"""Every 1.0 Strike under Echoing Strikes + Shades, additive copies (docs/strikes-echo-shades.md).

Tooltip arithmetic (poe2db, fetched 2026-12-04), untested. Copies are additive (owner assumption 2026-12-03):
one use = 1 + 0.5 x afterimages + 0.5 x Shades copies of the copied part. What matters per Strike is which part of
its damage each copy repeats:
- "copied": hits every copy lands (own hits, and payoffs whose condition the hit does not use up: Frozen, Shocked
  refreshed, Parried not consumed, Bleeding);
- "once": payoffs that consume a state on the target (Shock, Parried, Blood Loss, Engulf, Primed for Stun) or are
  limited per target (Rapid Assault spearheads). The first copy takes them; the rest add nothing;
- "shade_only": parts Shades repeat but afterimages don't (Worldcutter's Sand Stance Sandstorm, as in sim_eclipse).
Weapon units = % x (base average x 3 for a good rare's local mods) / 100 x Eclipse Ambush (1.9), the unit of
sim_shadow_assault. Values are L20 (L13 poe2db numbers x1.405 where only L13 is listed). Guessed shares are in notes.

Run: python -m pos_pipeline.sim_strikes_echo
"""
from __future__ import annotations

from dataclasses import dataclass

AFTERIMAGES = 14.0       # Deadeye max-Frenzy plan (sim_ascend)
SHADES = 5               # 3 + 2 tree
ECHO_CD = 12.8
INC_AS = 0.5
ECLIPSE = 1 + 0.03 * 30
RARE_LOCAL = 3.0
L13 = 1.405
BASES = {  # type: (base, average physical, attacks per second), PoB Data/Bases, best non-rune base
    "2H sword": ("Ultra Greatsword", 95.5, 1.3),
    "1H sword": ("Dark Blade", 54.0, 1.55),
    "dagger": ("Cinquedea", 41.5, 1.55),
    "2H mace": ("Ironwood Greathammer", 150.5, 1.0),
    "spear": ("Grand Spear", 70.0, 1.4),
    "quarterstaff": ("Dreaming Quarterstaff", 116.0, 1.5),
    "talisman": ("Jade Talisman", 126.0, 1.1),
}


@dataclass(frozen=True)
class Strike:
    name: str
    weapon: str
    copied: float               # % per use that every copy repeats
    once: float = 0.0           # % per use that lands once (state consumed / per-target limit)
    shade_only: float = 0.0     # % per use Shades repeat, afterimages don't
    speed: float = 1.0          # skill attack speed multiplier (uses per weapon attack)
    use_time: float | None = None   # own attack time overrides speed
    payoff: str = "hit"         # hit | stacks | capped
    needs: str = ""
    resource: str = ""
    note: str = ""


def strikes() -> list[Strike]:
    return [
        # 2H / 1H sword: Echoing in hand, no swap
        Strike("Worldcutter", "2H sword", 2060, shade_only=8 * 111, use_time=2.67 / (1 + INC_AS),
               note="3 stages, sum rule; Sand Stance Sandstorm"),
        Strike("Haemorrhage", "2H sword", 103 + 250, speed=0.9, payoff="stacks", needs="target Bleeding",
               note="every slash on a Bleeding target erupts 250%; Bleeding is not consumed; needs a bleed source"),
        Strike("Perforate", "2H sword", 3 * 140 + 6 * 56, speed=1.3 * 3 / 4, payoff="hit",
               note="3 stabs + drill (6 hits at 0.15 s guessed) over ~4 attack times"),
        Strike("Charged Slash", "2H sword", 133 * L13 + 129 * L13, speed=1.15,
               note="Ready Stance spin + 1 of 5 projectiles on one target (guess); charges Buried Blades"),
        Strike("Bloodied Blade", "2H sword", 2 * 187, speed=0.5,
               note="2 slashes, +0.5 s attack time; gore explosion needs Parried (no buckler on a 2H)"),
        Strike("Bloodied Blade, Parried target", "1H sword", (2 * 187 + 235) * 1.5, speed=0.5, payoff="stacks",
               needs="Parry (buckler)", note="explosion not consumed; Parried = 50% more attack damage taken, 2 s"),
        Strike("Engage, Parried target", "1H sword", 144 * L13 * 1.5, once=249 * L13 * 1.5, payoff="capped",
               needs="Parry (buckler)", resource="+1 Frenzy per Parried consumed"),
        Strike("Sword Slash", "2H sword", 222 * L13, note="Ready Stance shockwave unpublished"),
        Strike("Sand Scour", "2H sword", 218, speed=0.8, resource="spends a Frenzy for disks (competes with Echoing)"),
        Strike("Cyclone", "2H sword", 78, speed=3.3, note="channel: one empowered use = one spin hit"),
        # dagger
        Strike("Shadow Assault (Ambush)", "dagger", 78 * L13, once=SHADES * 177 * L13, speed=1.1, payoff="capped",
               note="Shade dashes = one per Shade at full damage; afterimage-ordered dashes see docs/echo-shadow-assault.md"),
        Strike("Shadow Extraction", "dagger", 2 * 122 * L13, once=177 * L13, payoff="capped", needs="Engulfed target",
               note="backstab consumes Engulf"),
        Strike("Viper Strike", "dagger", (164 + 59) * L13, payoff="stacks",
               note="Ambush empowers Virulent Burst on next 3 melee hits; poison not counted"),
        Strike("Blade of Night", "dagger", 144 * L13, once=94 * L13, speed=0.8, payoff="capped",
               needs="Immobilise for the explosion", resource="Remnant 5 Darkness per explosion"),
        # 2H mace
        Strike("Perfect Strike", "2H mace", 1132, speed=0.3, note="Perfect Timing hit; copies get it? (test)"),
        Strike("Boneshatter", "2H mace", 312, once=724, speed=0.6, payoff="capped", needs="Primed for Stun",
               note="Heavy Stun uses up Primed: one shockwave"),
        Strike("Armour Breaker", "2H mace", 181, speed=0.8),
        # spear
        Strike("Primal Strikes (stab, Shocked)", "spear", 250 + 435, speed=0.8, payoff="stacks", needs="Shock source",
               note="stab spirit refreshes Shock; Final Strike's stampede consumes it (once)"),
        Strike("Blood Hunt", "spear", 243, once=487, payoff="capped", needs="Blood Loss", note="consumes Bleeding"),
        Strike("Fangs of Frost, Parried target", "spear", 296 * 1.5, once=449 * 1.5, speed=0.85, payoff="capped",
               needs="Parry (buckler)"),
        Strike("Disengage, Parried target", "spear", 308 * 1.5, once=490 * 1.5, speed=0.7, payoff="capped",
               needs="Parry (buckler)", resource="+3 Frenzy per Parried consumed"),
        Strike("Rapid Assault", "spear", 5 * 78 + 312, once=5 * 546, speed=0.4, payoff="capped",
               needs="a Detonator", note="limit 5 spearheads per target; 5 flurry hits guessed"),
        Strike("Cull the Weak", "spear", 281, resource="Frenzy on kill: 1 / rare 2 / unique 3"),
        Strike("Rake", "spear", 181 * 1.5, speed=0.7, note="up to 100% more by distance (half assumed)"),
        Strike("Whirling Slash", "spear", 218, speed=0.7, note="collapse needs leaving the storm; not counted"),
        # quarterstaff
        Strike("Shattering Palm (shards stack)", "quarterstaff", 109 + 374, speed=0.75, payoff="stacks",
               note="if each copy's shards explode separately"),
        Strike("Shattering Palm (one debuff)", "quarterstaff", 109, once=374, speed=0.75, payoff="capped"),
        Strike("Siphoning Strike, Shocked", "quarterstaff", 234, once=624, payoff="capped", needs="Shock source",
               resource="+1 Power Charge per Shock consumed"),
        Strike("Whirling Assault", "quarterstaff", 4 * 163, speed=0.85 / 2.0, note="4 spins guessed"),
        Strike("Crushing Fear", "quarterstaff", 343, note="unique skill; 1,449% shockwave only on kill"),
        Strike("Flicker Strike", "quarterstaff", 327, speed=0.5, note="+2 Strikes per Power Charge (none assumed)"),
        Strike("Killing Palm", "quarterstaff", 281, speed=0.75, resource="Power on kill"),
        Strike("Ice Strike", "quarterstaff", (187 + 187 + 405) / 3, speed=1.4 * 3 / 4),
        Strike("Tempest Flurry", "quarterstaff", (140 + 140 + 270 + 421) / 4, speed=1.4 * 4 / 5),
        Strike("Staggering Palm", "quarterstaff", 250, speed=0.75, note="projectile buff after Heavy Stun"),
        Strike("Hand of Chayula", "quarterstaff", 209, speed=0.8, note="triggers socketed Marks (Sniper's Mark: Frenzy?)"),
        # talisman (shapeshift)
        Strike("Shred, Frozen target", "talisman", (125 + 109 + 374) / 3 + 3 * 140 * 4 / 3, speed=2.0, payoff="stacks",
               needs="boss Frozen", note="3 Ice Fragments per hit on Frozen; Freeze not consumed"),
        Strike("Lunar Assault", "talisman", 125 * 3, speed=1.1, note="3 hits guessed"),
        Strike("Rend", "talisman", 343, speed=0.9),
        Strike("Maul", "talisman", 290, resource="5 Rage per hit (Rage conflicts with Darkness)"),
    ]


def copies(a: float = AFTERIMAGES, s: int = SHADES) -> float:
    return 1 + 0.5 * a + 0.5 * s


def _unit(st: Strike) -> float:
    _, avg, _ = BASES[st.weapon]
    return avg * RARE_LOCAL / 100 * ECLIPSE


def use_time(st: Strike) -> float:
    if st.use_time is not None:
        return st.use_time
    return 1 / (BASES[st.weapon][2] * st.speed * (1 + INC_AS))


def burst(st: Strike, a: float = AFTERIMAGES, s: int = SHADES) -> float:
    """Weapon units from one empowered use under Eclipse."""
    pct = st.copied * copies(a, s) + st.once + st.shade_only * (1 + 0.5 * s)
    return pct * _unit(st)


def sustained(st: Strike, a: float = AFTERIMAGES, s: int = SHADES) -> float:
    """Weapon units per second inside Eclipse: Shades on every use, afterimages on one use per cooldown."""
    per_use = (st.copied + st.shade_only) * (1 + 0.5 * s) + st.once
    echo = 0.5 * a * st.copied / max(ECHO_CD, use_time(st))
    return (per_use / use_time(st) + echo) * _unit(st)


def report() -> str:
    wc = next(x for x in strikes() if x.name == "Worldcutter")
    b0, s0 = burst(wc), sustained(wc)
    out = ["| Strike | weapon | payoff | burst (one echoed use) | vs WC | sustained /s | vs WC | needs | resource / note |",
           "|---|---|---|---|---|---|---|---|---|"]
    for st in sorted(strikes(), key=lambda x: -burst(x)):
        b, s = burst(st), sustained(st)
        out.append(f"| {st.name} | {st.weapon} | {st.payoff} | {b:,.0f} | {b / b0:.2f} | {s:,.0f} | {s / s0:.2f} | "
                   f"{st.needs} | {'; '.join(x for x in (st.resource, st.note) if x)} |")
    return "\n".join(out)


if __name__ == "__main__":
    print(f"copies per empowered use: {copies():.1f}\n")
    print(report())
    print()
    print(supports_report())


# --- Supports (owner 2026-12-04: "with supports also", "include those being added in 1.0") -----------------------
# poe2db text, fetched 2026-12-04. Multipliers apply to the stated scope only.
OLROTH_EXTRA_USES = 2       # Olroth's Conviction (Lineage, 0.5): "Supported Skills Empower 2 additional Skill uses"
PREMEDITATION = 1.15        # "Skills Empowered by Supported Skills deal 15% more Damage" (on Echoing)
OVERCHANNEL = 1.15          # 1.0: channel 1.5 s -> 15% more (Worldcutter's channel is 1.78 s)
CULMINATION_II = 1.40       # 4% more per Combo, max 10, built by other melee Strikes within 6 s
COMBO_FINISHER_II = 1.40    # 40% more, needs 5 Combo per use


def worldcutter_with_supports(olroth: bool = True, premed: bool = True, overchannel: bool = True,
                              culmination_on_echo: bool = True) -> dict[str, float]:
    """Sustained and burst for Worldcutter with Echoing supports. Culmination is charged only for echoed uses
    (10 Combo from ~10 other melee hits before each echo); other uses don't pay the Combo."""
    wc = next(s for s in strikes() if s.name == "Worldcutter")
    u, ut = _unit(wc), use_time(wc)
    allm = OVERCHANNEL if overchannel else 1.0
    echo_m = allm * (PREMEDITATION if premed else 1.0) * (CULMINATION_II if culmination_on_echo else 1.0)
    uses = 1 + (OLROTH_EXTRA_USES if olroth else 0)
    per = (wc.copied + wc.shade_only) * (1 + 0.5 * SHADES) / ut * u * allm
    echo = 0.5 * AFTERIMAGES * wc.copied / ECHO_CD * u * uses * echo_m
    # each echoed use also carries the base use's Culmination/Premeditation bonus
    base_bonus = (wc.copied + wc.shade_only) * (1 + 0.5 * SHADES) * u * allm * (echo_m / allm - 1) * uses / ECHO_CD
    burst_one = burst(wc) * echo_m
    return {"sustained": per + echo + base_bonus, "burst_one": burst_one, "burst_window": burst_one * uses}


def shadow_assault_crescendo_gain(crescendo: bool = True) -> float:
    """Outside Eclipse (no Ambush): a 3-hit combo ends in one Final Strike; Crescendo lets the Final Strike run twice,
    so 4 hits give 2 Final Strikes (dashes x1.5 per hit), capped by the Shade dash rate (sim_shadow_assault)."""
    from . import sim_shadow_assault as SA
    finals = SA.SA_STRIKES * ((2 / 4) if crescendo else (1 / 3))
    return SA.SA_PCT * SA.SA_STRIKES + SA.W().shades_dagger * SA.DASH_PCT * min(finals, SA.DASH_RATE)


def supports_report() -> str:
    b = worldcutter_with_supports(False, False, False, False)
    rows = [("none", b),
            ("Overchannel (1.0)", worldcutter_with_supports(False, False, True, False)),
            ("+ Premeditation on Echoing", worldcutter_with_supports(False, True, True, False)),
            ("+ Culmination II before each echo", worldcutter_with_supports(False, True, True, True)),
            ("+ Olroth's Conviction on Echoing (3 empowered uses)", worldcutter_with_supports(True, True, True, True)),
            ("Olroth's Conviction alone", worldcutter_with_supports(True, False, False, False))]
    out = ["| Worldcutter supports | sustained /s | x | one echoed use | empowered window (per cast) |",
           "|---|---|---|---|---|"]
    for n, r in rows:
        out.append(f"| {n} | {r['sustained']:,.0f} | {r['sustained'] / b['sustained']:.2f} | {r['burst_one']:,.0f} | "
                   f"{r['burst_window']:,.0f} |")
    s0, s1 = shadow_assault_crescendo_gain(False), shadow_assault_crescendo_gain(True)
    out += ["", f"Shadow Assault outside Eclipse, % per second: {s0:,.0f} without Crescendo, {s1:,.0f} with "
                f"(x{s1 / s0:.2f})"]
    return "\n".join(out)
