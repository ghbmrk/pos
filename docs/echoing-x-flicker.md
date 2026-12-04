# Echoing Strikes x Flicker Strike (first principles, blind pass)

Date: 2026-12-04. Sources: poe2db.tw pages for both skills, fetched 2026-12-04. No earlier repo docs
were read before the conclusions below. All numbers are estimates; nothing here is tested in game.

## Sourced facts (poe2db, 2026-12-04)

Echoing Strikes (Spell, Buff, Duration; Tier 9; cost 18 mana; cooldown 12.8 s; cast 0.8 s):
- Requires: One Hand Sword, Two Hand Sword.
- "Consuming your Frenzy Charges on use to Empower your next Strike to create afterimages that use that
  same Strike in additional locations. Empower duration is 10 seconds."
- "50% less damage with Afterimages." "Creates 2 afterimages and 1 additional afterimage per Frenzy Charge Consumed."

Flicker Strike (Attack; AoE, Melee, Strike; Tier 13; L20 327% of base, 50% of base attack speed):
- Requires: Quarterstaves.
- "Teleport to an enemy and Strike them. Consumes Power Charges to perform additional teleporting Strikes on
  nearby enemies. Teleports and Strikes 2 additional times per Power Charge, with 285% more Attack Speed."
- "You cannot gain Power Charges while using this Skill."
- Quality: 0-20% more Critical Hit Chance; 0-20% chance to not remove Charges on use.
- Skill types: Attack, Melee, MeleeSingleTarget, Area, ConsumesCharges, SkillConsumesPowerChargesOnUse.
- Version history on the page still describes the 0.3.0 quality (+% more damage per Power Charge), which differs
  from the quality line shown; the shown text is assumed current (1.0) but this is unconfirmed.

## The brakes, and how each could break

1. Weapon gate (hard). Echoing needs a sword; Flicker needs a quarterstaff (two-handed). No loadout holds both.
   The only route: cast Echoing on weapon set 1 (sword), swap to set 2 (quarterstaff), then Flicker inside the
   10 s Empower window. This works only if the Empower buff survives the swap and is spent by a non-sword Strike.
   Inference: the requirement is checked to use Echoing, and the Empower is a player buff keyed on "next Strike",
   which Flicker is. Plausible, not certain. If it fails, the pairing is dead.
2. What an afterimage copies. "Use that same Strike" can mean (a) the whole skill use, including the number of
   Power Charges the player consumed, or (b) one Strike, or a use that tries to consume charges itself and finds none.
3. Lone target. Extra strikes go to "nearby enemies". If they cannot repeat on the same enemy, a boss alone gets
   one strike per use. Flicker builds that boss in 0.x suggest repeats happen (inference, not sourced text).
4. Cooldown. One empowered use per 12.8 s, versus Flicker uses limited by Power Charge income.

## The scaling shape

Let F = Frenzy consumed by Echoing, P = Power consumed by Flicker, A = 2 + F afterimages.
Strike-equivalents per empowered use (each strike 327% at L20):

| Reading | Formula | F=P=3 | F=P=6 |
|---|---|---|---|
| Flicker alone | 1+2P | 7 | 13 |
| (a) afterimages replay the full use with P inherited | (1+0.5A)(1+2P) | 24.5 (x3.5) | 65 (x5.0) |
| (b) afterimages do one strike, or consume 0 charges | (1+2P)+0.5A | 9.5 (x1.36) | 17 (x1.31) |

Reading (a) is the only above-intent result: two independent charge pools (Frenzy and Power) multiply each other,
and the afterimages reuse a charge count they never paid for. Each pool has its own scalers (max charges,
generation), so the product scales on both axes. Reading (b) is a small additive bonus.

Also favourable (inference): Flicker seeks its own targets, so an afterimage that runs the skill should teleport to
an enemy rather than swing at an empty offset point, which is the usual failure of position-copy effects.

Sustained value is lower than burst. If Power income allows N Flicker uses per 12.8 s and one is empowered,
the cycle gain is (N - 1 + g) / N with g the burst factor. At N = 4, F=P=3: reading (a) gives x1.6, reading (b) x1.1.
The cycle also pays a cast (0.8 s) and two weapon swaps. So the pairing is a burst opener (boss phases, rares),
not a sustained engine, unless the cooldown is cut hard.

## Build layer: ascendancy, tree, supports, gear, other skills

Sourced from poe2db pages fetched 2026-12-04 (Ascendancy_class, Notable, Support_Gems, Unique_item). Default
maximum Frenzy and Power Charges = 3 each (PoB data, pre-1.0 pin; assumed unchanged). Duelist ascendancies are
not on poe2db yet, so they are not covered.

### Charge scalers (sourced text)

| Source | Text | Acts on |
|---|---|---|
| Deadeye: Thrilling Chase | Benefits from consuming Frenzy Charges for your Skills have 50% chance to be doubled | afterimages per Frenzy |
| Deadeye: Avidity | 50% chance when you gain a Frenzy Charge to gain an additional one | Frenzy refill |
| Support: Heightened Charges | Benefits from consuming Charges for Supported Skill have 20% chance to be doubled | both skills |
| Support: Perpetual Charge | 25% chance to not remove Charges but still count as consuming them | refill on both |
| Notable: One with the Storm | Quarterstaff Skills that consume Power Charges count as consuming 1 additional Power Charge | Flicker +2 strikes |
| Notables: Fervour +2, Frenetic +1, Savagery +1, Prize of the Hunt +1 (Unseen Path) | Maximum Frenzy | F |
| Notables: Overflowing Power +2, Lust for Power +1, The Power Within +1, Gift of the Plains +1 (Unseen Path) | Maximum Power | P |
| Boots: Darkray Vectors (+1 max Frenzy) or Powertread (+1 max Power, 12% crit damage bonus per Power Charge) | same slot | F or P |
| Flicker quality | 0-20% chance to not remove Charges | P refill |

Plausible endgame ceiling (inference; tree reach unverified): F = 3+2+1+1 = 7, plus Prize of the Hunt (Unseen Path, access unverified) = 8;
P = 3+2+1+1 = 7 with Powertread; One with the Storm makes Flicker count P+1.

### Ascendancy ranking for this pairing (recommendation)

1. Deadeye. Thrilling Chase doubles afterimages per Frenzy half the time; Heightened Charges on Echoing adds 20%.
   If the two rolls are independent, chance of doubling = 1 - 0.5 x 0.8 = 60%, so A = 2 + 1.6F.
   Avidity refills Frenzy between casts. Only ascendancy found that multiplies the Echoing side.
2. Amazon. Predatory Instinct: 50% more damage vs enemies with an Open Weakness, revealed on Rare and Unique enemies
   (a flat x1.5 on every hit, afterimages included). Elemental Surge triggers "when you Consume a Charge", which both
   skills do. In for the Kill: 40% increased Skill Speed. No charge multiplier.
3. Invoker. Native quarterstaff class; crits ignore non-negative elemental resistance; Elemental Expression on melee
   crit (more triggers if afterimage hits count as yours). No charge multiplier.
- Avoid Lich: Price of Power makes spells consume a Power Charge, and Echoing is a spell, so it eats Flicker's fuel.

### Supports

- Flicker: Heightened Charges (20% chance each use: 2 strikes per Power Charge become 4), Perpetual Charge (refill),
  Close Combat I (20% more within 1 m; teleport puts the player adjacent), Ancestral Call II (boost every 3 s),
  physical scalers (Brutality, Heavy Swing, Impale). Avoid Ferocity on Flicker: it consumes Frenzy, which Echoing needs.
- Echoing: Heightened Charges (more afterimages), Perpetual Charge (keeps some Frenzy for the next cast).
- Open: whether Heightened Charges and Thrilling Chase roll per use or per charge, and whether they stack.

### Gear

- Weapon set 1: any sword; it only casts Echoing. Weapon set 2: the highest-damage quarterstaff (a rare high-physical
  staff, or Duality: 200-300% increased Physical Damage and Critical Damage Bonus).
- Boots: Powertread beats Darkray Vectors at F=8, P=6 under reading (a): +1 P adds +2.4 strikes on ~17 (~+14%),
  +1 F adds +0.8 afterimage-equivalents on ~8.4 (~+10%), and Powertread also gives crit damage.
- Charge income: Voll's Protector (25% chance for a Power Charge on Critical Hit), Breath of the Mountains charm
  (Power Charge on use), Valako's Roar charm (Frenzy Charge on use), Eternal Subjugation/Fervour jewel lines.
  Avoid Redflare Conduit: it loses all Power Charges at maximum, so a full stack is never held.
- Weapon Set passive points (inference): charge maxima could be split by set (Frenzy nodes on the sword set, Power
  nodes on the staff set), since Frenzy is spent before the swap. Cost: Frenzy gained while on the staff set caps
  at that set's lower maximum. Check whether swapping drops excess charges.

### Endgame burst estimate (Deadeye, F=8, P=6, One with the Storm, Heightened Charges on both)

- Flicker strikes per use: 1 + 2 x 1.2 x 7 = 17.8. Afterimages: A = 2 + 1.6 x 8 = 14.8, echo factor 1 + 0.5A = 8.4.
- Reading (a): 17.8 x 8.4 = ~150 strike-equivalents, x8.4 over a plain Flicker use (~49,000% of base at L20 327%).
- Reading (b): 17.8 + 7.4 = ~25, x1.4.
- Amazon instead: echo factor 1 + 0.5 x (2 + 1.2 x 8) = 6.8, times 1.5 vs rares = ~10.2 effective, but only on rares
  and uniques; Deadeye's edge grows with F. The two are close; Deadeye wins on clear, Amazon on bosses if Open
  Weakness is reliable.
- Sustained: one empowered use per 12.8 s (about 9 s with ~40% increased Cooldown Recovery Rate from notables such
  as Temporal Mastery 16%, Multitasking 12%, Forthcoming 10%). With 4 Flicker uses per cycle, reading (a) gives
  about (3 + 8.4) / 4 = x2.9 sustained; reading (b) about x1.1. Both Frenzy (8) and Power (6) must refill each cycle.

## Verdict

- Recommendation: worth one in-game test session; do not build around it before then.
- If tests 1-3 below pass, it is a x3.5 (base charges) to ~x8.4 (Deadeye endgame) burst on one Flicker use, and
  the only found case where two separate charge pools multiply each other.
- If test 1 fails, the pairing cannot exist. If test 2 shows reading (b), it is ~x1.3-1.4 burst and not worth the swap.

## Tests that decide it (target dummy, single target)

1. Empower survives the swap: cast Echoing (sword set), swap to quarterstaff, use Flicker. Afterimages appear or not.
2. What afterimages copy: F=0 (2 afterimages), P=1 (Flicker alone = 3 strikes). Count hits:
   9 = reading (a); 5 = reading (b); 3 = no Empower.
3. Lone-target repeats: on a lone dummy, P=3 Flicker without Echoing should land 7 hits.
4. Afterimage targeting: do afterimages teleport to the target, or strike at fixed offsets and miss?
5. Does the Empower get spent by the first strike only (then reading (a) collapses toward (b))?
6. Do Thrilling Chase and Heightened Charges double afterimages (count afterimages at F=1: 3 normal, 4 doubled)?
7. Do afterimages inherit One with the Storm's extra counted charge and Heightened Charges' doubled strikes?

Sources: https://poe2db.tw/us/Echoing_Strikes, https://poe2db.tw/us/Flicker_Strike
