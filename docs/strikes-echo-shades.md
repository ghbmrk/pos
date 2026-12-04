# Every 1.0 Strike under Echoing Strikes + Shades (additive copies)

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUXpzuUE5sm8LNNKxJ9zXxpu): "Deep dive on all strikes + echoing + shades".

Assumptions, all owner-set in this thread:
- **Copies are additive.** One empowered use = 1 + 0.5 × 14 afterimages + 0.5 × 5 Shades = **10.5 copies** of whatever
  part a copy repeats.
- **Empower survives a weapon swap**, so Strikes on any weapon can take the echo.
- Deadeye max-Frenzy plan; every attack Ambushes under Eclipse (x1.9).

Numbers come from `python -m pos_pipeline.sim_strikes_echo`. They are tooltip arithmetic from poe2db (fetched
2026-12-04) and untested. Unit: weapon units = % × (best base average × 3 for a rare's local mods) / 100 × 1.9, the same
unit as docs/echo-shadow-assault.md. Echoed Worldcutter there is 134.7k.

## The rule that sorts every Strike

What a copy repeats decides whether a Strike gains from Echoing and Shades:

| Payoff type | Copies add | Examples |
|---|---|---|
| **Own hit** | every copy, 0.5 each | Worldcutter, Perfect Strike, Perforate, Whirling Assault |
| **Stacks: condition not used up** | every copy, payoff included | Frozen (Shred), Shock refreshed (Primal stab), Parried not consumed (Bloodied Blade), Bleeding (Haemorrhage), shards (Shattering Palm, if they stack) |
| **Capped: consumes a state or has a per-target limit** | first copy only | Shock consumed (Siphoning, Primal stampede), Parried consumed (Engage, Disengage, Fangs), Blood Loss (Blood Hunt), Engulf (Shadow Extraction, Blade of Night), Primed for Stun (Boneshatter), 5 spearheads (Rapid Assault), Buried Blade charge |

So under additive copies, the echo rewards **the biggest copied number per use**. A consumed payoff is worth the same
with 0 or 14 afterimages.

## Results (L20, one target)

| Strike | Weapon | Payoff | Burst, one echoed use | vs WC | Sustained /s | vs WC | Needs |
|---|---|---|---|---|---|---|---|
| **Worldcutter** | 2H sword | hit | **134,661** | 1.00 | 37,686 | 1.00 | |
| Perfect Strike | 2H mace | hit | 101,964 | 0.76 | 20,605 | 0.55 | do copies get Perfect Timing? |
| Shred | talisman | stacks | 57,513 | 0.43 | 66,260* | 1.76* | boss Frozen |
| Whirling Assault | quarterstaff | hit | 45,266 | 0.34 | 16,786 | 0.45 | 4 spins guessed |
| **Perforate** | 2H sword | hit | 43,211 | 0.32 | **29,635** | **0.79** | drill hits guessed (6) |
| Rapid Assault | spear | capped | 40,303 | 0.30 | 18,917 | 0.50 | Detonator; 5 spearheads max |
| Boneshatter | 2H mace | capped | 34,314 | 0.25 | 15,484 | 0.41 | Primed for Stun |
| Shattering Palm, shards stack | quarterstaff | stacks | 33,533 | 0.25 | 20,609 | 0.55 | |
| Bloodied Blade, Parried | 1H sword | stacks | 29,523 | 0.22 | 12,978 | 0.34 | Parry (buckler) |
| Primal Strikes stab, Shocked | spear | stacks | 28,698 | 0.21 | 17,566 | 0.47 | Shock source |
| Charged Slash | 2H sword | hit | 21,040 | 0.16 | 16,823 | 0.45 | |
| Siphoning Strike, Shocked | quarterstaff | capped | 20,372 | 0.15 | 22,314 | 0.59 | Shock source |
| Haemorrhage | 2H sword | stacks | 20,176 | 0.15 | 12,854 | 0.34 | target Bleeding |
| Disengage, Parried | spear | capped | 22,288 | 0.17 | 14,803 | 0.39 | Parry; **+3 Frenzy** |
| Shadow Assault (Ambush) | dagger | capped | 5,663 | 0.04 | 9,985 | 0.26 | |
| Blade of Night | dagger | capped | 5,338 | 0.04 | 3,958 | 0.11 | Immobilise |
| Cyclone | 2H sword | hit | 4,458 | 0.03 | 9,795 | 0.26 | channel |

The full 40-row table, with notes, is in the sim output. *Shred's sustained figure assumes a permanently Frozen boss,
which bosses don't allow, so it is an upper bound.

## Reading

1. **Echoed Worldcutter stays first, about 1.3x the next Strike.** The echo rewards one huge copied number per use.
   Worldcutter's 2,060% per use, times 10.5 copies, is the biggest. Perfect Strike (1,132% Perfect Timing hit, 2H mace)
   comes second, but only if copies get the Perfect Timing version.
2. **Capped payoffs are dead weight for the echo.** Siphoning, Boneshatter, Blood Hunt, Fangs, Engage, Disengage,
   Shadow Extraction, Blade of Night and Rapid Assault all consume a state, or hit a limit, on the first copy.
3. **Stacking payoffs are the only Strikes whose special effect scales with copies.** Shred (Frozen) has the highest
   ceiling. The rest are Bloodied Blade on a Parried target, the Primal stab on a Shocked boss, Haemorrhage on a
   Bleeding target, and Shattering Palm if its shards stack. Each needs a condition the boss must hold at the moment of
   the echo.
4. **Perforate is the best second skill on the same sword: 0.79x sustained, no swap.** That depends on the drill hit
   count, which is unpublished. It fits Eclipse gaps or a boss that can't be channelled on.
5. **Dagger Strikes are the weakest for damage.** A dagger base is under half of a 2H sword's. Shadow Assault's value
   is the Glory battery (docs/echo-shadow-assault.md), not damage.

## Resource Strikes: the Frenzy angle

Frenzy is the limit on afterimages (docs/ascendancy-worldcutter.md). Three Strikes make Frenzy:
- **Disengage (spear): "Grants 3 Frenzy Charges on Parried Consumption".** Parry needs a buckler, so this set would be
  spear + buckler. One Parry every ~4 s (guess) is +0.75 Frenzy/s, doubled to +1.5/s by the summed extra-charge chance.
  Frenzy income goes from 0.79/s to about 2.3/s. That covers a full 8 Frenzy each cast even at double cooldown
  recovery, so cooldown recovery becomes worth stacking: **+12% sustained at +30% recovery, +40% at +100%** (sim_ascend,
  product reading; additive is directionally the same).
- Engage (sword + buckler): +1 Frenzy per Parried consumed.
- Cull the Weak (spear): 1/2/3 Frenzy per kill by rarity. This helps mapping only.

Near miss: Parried makes the target take **50% more attack damage for 2 s**. An echoed Worldcutter can't land inside
that window, because the swap back to the 2H (0.5 s) plus a 1.78 s channel is longer than 2 s.

## Supports (existing and new in 1.0)

Owner follow-ups: "With supports also" and "Include those being added in 1.0". Text is from poe2db (2026-12-04). The
model is in `supports_report()` in the same sim.

**Supports on Echoing Strikes (they act on the empowered use, copies included):**
- **Olroth's Conviction** (Lineage, 0.5): "Supported Skills Empower 2 additional Skill uses". One cast with one Frenzy
  spend gives **3 empowered Strikes**. Its allowed type is "skills that Empower a specific number of other skills".
  Barrage, which also spends Frenzy to empower the next attack, is on its supported list. Echoing (1.0) isn't listed
  yet, but it fits the same type. It also adds 100% of the mana cost as a Runic Ward cost, so a Runic Ward source
  (amulet, flask or staff mod) is needed. **This is the largest support effect found.**
- **Premeditation**: empowered skills deal 15% more damage.
- Murderous Intent (empowered skills Cull), Infernal Empowerment (1.0: empowered melee attacks Combust on kill),
  Unerring Power, Volatile Power: mapping or utility only.

**Supports on Worldcutter:**
- **Overchannel (1.0)**: after 1.5 s of channelling, 15% more damage. Worldcutter channels 1.78 s, so every use qualifies.
- **Culmination II**: 4% more per Combo, 10 max, so up to 40% more. Combo comes from other melee Strikes landing in
  the 6 s before. Used only before the echo: about 10 quick hits (Perforate's stabs and drill) and then the echoed
  Worldcutter. Combo Finisher II is the same 40%, but every use needs 5 Combo.
- Ancestral Call can't support channelled skills. An Ancestral Boost only adds 2 extra targets on a Strike, so it does
  nothing on a boss.

| Worldcutter supports | Sustained /s | x | One echoed use | Empowered window per cast |
|---|---|---|---|---|
| none | 37,686 | 1.00 | 134,661 | 134,661 |
| Overchannel (1.0) | 43,339 | 1.15 | 154,860 | 154,860 |
| + Premeditation on Echoing | 45,154 | 1.20 | 178,090 | 178,090 |
| + Culmination II before each echo | 50,719 | 1.35 | 249,325 | 249,325 |
| **+ Olroth's Conviction (3 empowered uses)** | **79,584** | **2.11** | 249,325 | **747,976** |
| Olroth's Conviction alone | 49,951 | 1.33 | 134,661 | 403,984 |

With Olroth's Conviction, Culmination on all three uses is an upper bound. That would need about 10 other melee hits
before each of the three Worldcutters, inside the 10 s Empower window, and it may not fit.

**Shadow Assault: Crescendo I/II.** "Final Strike ... can be performed twice in succession." Outside Eclipse a 3-hit
combo ends in one Final Strike. With Crescendo, 4 hits give 2 Final Strikes, so Shade dashes per hit rise 1.5x. That
is still under the Shade dash-rate cap. Shadow Assault rises from 2,482 to 3,499 %/s (**x1.41**), and the extra dash
hits feed Grim Bargain, so the Glory battery refills faster as well. Under Eclipse an Ambush already does the Final
Strike immediately. Ancestral Crescendo (an Ancestrally Boosted Final Strike) only adds targets.

**Other 1.0 supports worth knowing:**
- **Volatile Shades**: 125% explosion on each Shade's death (docs/afterimages-x-shades.md lead).
- **Glorious Carnage**: Glory skills gain 1 Glory per kill, which helps Eclipse uptime while mapping.
- **Abundant Remnants**: 25% chance for an extra Remnant, so more Darkness from Blade of Night.
- **Impaling Blade II**: a 343% sword on a 5 s cooldown when a Strike hits. It's capped by the cooldown, so copies
  don't add.
- **Open Wound II**: 15% increased physical damage taken while the target bleeds from the supported skill. Helps if
  Worldcutter runs in Blood Stance.
- Elemental Penetration (30%), Sandstorm (+40% lightning on Sand Disks), Eroding Sands, Shattering Parry, Galvanising
  Blades, Gouge, Living Lightning, Fan the Flames: side pieces.

## Recommendation

- Keep **echoed Worldcutter** as the boss hit. Nothing on the list beats it per use.
- Supports: **Olroth's Conviction + Premeditation on Echoing, Overchannel + Culmination II on Worldcutter**: about
  x2.1 sustained and three echoed Worldcutters per cast. Olroth's is a Lineage drop, so price and availability decide it.
  Crescendo on Shadow Assault if it stays as the Glory battery.
- Second weapon set: **spear + buckler for Parry → Disengage Frenzy**, if a Parry every few seconds is realistic on
  bosses. It is the only Strike-side fix for the Frenzy limit, and it unlocks cooldown-recovery stacking.
- Same-weapon filler: **Perforate**, if the drill lands about 6 hits. Otherwise Charged Slash (clear + Shock).

## Tests at 1.0

1. Perforate drill hit count on one target.
2. Perfect Strike echoed: do copies use the Perfect Timing hit?
3. Disengage: Frenzy per Parry with Avidity; how often a boss can be Parried.
4. Stacking payoffs: Shred fragments from afterimages on a Frozen dummy; Shattering Palm explosion count with 2
   afterimages (3 = stack, 1 = one debuff).
5. Bloodied Blade: does the gore explosion consume Parried? (text says no)
6. Olroth's Conviction on Echoing Strikes: does it socket, and do all 3 empowered uses get the full afterimage count?
7. Culmination: do afterimage or Shade hits of another Strike build Combo?
