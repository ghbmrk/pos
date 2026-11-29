# One massive Strike under Echoing Strikes (sword off-hand question)

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUDHC3cPbjbr2VhdS9B27csN): "explore a build that uses sword offhand to max
afterimage a single massive hit". Everything is an estimate: the hosts are 1.0 or channelled skills that PoB can't
time. Numbers come from `python -m pos_pipeline.sim_single_hit` (tooltip arithmetic, switches for each unknown).

## Summary

1. **A sword in the off-hand doesn't free the main hand.** In PoB's model of PoE2 (from game data), a skill that names
   weapon types is disabled if *either* equipped weapon doesn't match: "Off Hand weapon is not usable with this skill"
   and "Main Hand weapon is not usable" (`CalcActiveSkill.lua` ~543-563). Echoing Strikes names "One Hand Sword, Two
   Hand Sword" and is checked the same way (spells included). So mace + sword turns off both Echoing Strikes and a mace
   Strike such as Perfect Strike. The only bypass in the data is "Counts as all One Handed Melee Weapon Types", which no
   PoE2 unique carries (pinned 0.5 data or the 1.0 unique list on poe2db). Game behaviour still needs a 5-minute check
   at 1.0, but there is no reason to expect it to differ.
2. **Best single-hit host is already a sword skill: Worldcutter** (new 1.0, Two Hand Sword, Strike, Channelling,
   3 Stages, "200% more Damage per additional Stage", 2.67 s own attack time). At gem level 20 and 20% quality one
   full-stage hit is about 2,060% attack damage (3,800% if stages multiply), against Perfect Strike's 1,528% with
   Window of Opportunity. It needs no off-hand and no swap.
3. **Echoing Strikes on one hit is a burst tool, not a scaling engine.** The empowered hit plus afterimages is
   1 + 0.5 x (2 + F): x6 at 8 Frenzy, x8 with Deadeye's Thrilling Chase, x16 if an Eclipse Ambush (about x2) is
   carried by every afterimage. But only one hit in each 12.8 s cooldown is echoed, so sustained damage rises only
   x2.1-4.5 (x6.2 with 50% cooldown recovery). Infernal Step gets the full multiplier on its whole 10-20 s use, which
   is why it stays the main build.
4. **Where a sword off-hand does help:** Giant's Blood with two 2H swords (second weapon's global lines, as in the
   two-Oro's set) or dual one-hand swords. Neither adds afterimages. Worldcutter has no "both weapons hit" line (unlike
   Perfect Strike and Boneshatter), so dual-wielding it most likely alternates weapons rather than hitting twice.

Recommendation: keep Infernal Step as the main build. Treat "Worldcutter + Echoing + Eclipse" as a boss-phase burst
option on the same 2H sword (no gear change) and as the fallback if Infernal Step's multi-strike replay or
cancelability fails at 1.0. Don't build around a sword off-hand.

## Sources

| Fact | Source |
|---|---|
| Echoing Strikes: Spell, Tier 9, 12.8 s cooldown, 0.8 s cast, "Requires: One Hand Sword, Two Hand Sword", "Empower your next Strike to create afterimages that use that same Strike in additional locations", "50% less damage with Afterimages", "2 afterimages and 1 additional afterimage per Frenzy Charge Consumed", Empower 10 s | poe2db.tw/us/Echoing_Strikes (2026-11-29) |
| Worldcutter: L13 282%, attack time 2.67 s, "Requires: Two Hand Sword", 3 max Stages, 200% more per additional Stage, quality (0-10)% more per Stage, channelling ends 1 s after max Stages | poe2db.tw/us/Worldcutter (2026-11-29) |
| Perfect Strike: 30% attack speed, perfect hit 1,132% at L20, "While Dual Wielding, both weapons hit with 30% less damage", One/Two Hand Mace | poe2db.tw/us/Perfect_Strike; PoB `act_str.lua` |
| Window of Opportunity: 35% more when released with Perfect Timing, 35% shorter window | poe2db.tw/us/Window_of_Opportunity_I |
| Weapon-type check on both hands; "Counts as all One Handed Melee Weapon Types" (`countsAsAll1H`) bypass | PoB `Modules/CalcActiveSkill.lua` 319-335, 543-563; `Data/ModItemExclusive.lua` (mod exists, no PoE2 unique uses it) |
| Giant's Blood: wield 2H axes, maces and swords in one hand; triple attribute requirements | poe2db.tw/us/Giants_Blood |
| Thrilling Chase: "Benefits from consuming Frenzy Charges for your Skills have 50% chance to be doubled" | poe2db.tw/us/Deadeye |
| Siege of Sands (Elysium 1H sword) has no Strike tag, so Echoing can't copy it | poe2db.tw/us/Siege_of_Sands |

## Host ranking (single hit, Strike tag required)

Pinned 0.5 data has no Strike skill type, so candidates come from gem tags (`Data/Gems.lua`) plus the 1.0 gem list.

| Host | Weapon | Max hit (attack damage) | Note |
|---|---|---|---|
| Worldcutter | 2H sword | ~2,060% (sum rule) to ~3,800% (product rule) | Native sword: Echoing needs no swap. Long cleave line, so afterimages "in additional locations" are likely to reach a boss |
| Perfect Strike | 1H/2H mace | 1,528% with Window of Opportunity | Needs a weapon swap for Echoing (2 swaps per cycle). Narrow timing window |
| Boneshatter shockwave | mace | 724% (x1.5 vs Unique) | Needs Primed for Stun; one Heavy Stun per boss window |
| Siphoning Strike, Rapid Assault | staff, spear | 624%, 546% | Spear/staff, no sword, swap needed |

## The multiplier stack on the one hit

| Bucket | Size | Status |
|---|---|---|
| Worldcutter stages | x5.2 (x9.6 if per-stage "more" multiplies) | Tooltip; stacking rule unknown |
| Afterimages 1 + 0.5 x (2 + F) | x6 at F=8, x8 with Thrilling Chase | Tooltip; Thrilling Chase on afterimage count assumed |
| Eclipse Ambush | ~x2 at 30 Darkness | Earlier docs; afterimages inheriting it unknown |
| Other "next Strike" empowers (Whispers of the Damned extra chaos, Intimidate shockwave, Knight Empowered) | +, per use | Concentrate on one hit; afterimage inheritance unknown |
| Heft, Rage, crit | generic | Same for any host |

Calculator rows (`python -m pos_pipeline.sim_single_hit`). Burst = empowered hit + afterimages vs one plain hit.
Cycle DPS = one Echoing per cooldown vs spamming the plain host.

| case | afterimages | hit (attack dmg) | burst x | cycle DPS x |
|---|---|---|---|---|
| Worldcutter, F=8 | 10 | 2,060% | 6.0 | 2.12 |
| + Deadeye Thrilling Chase | 14 | 2,060% | 8.0 | 2.59 |
| + Eclipse Ambush x2, inherited | 14 | 2,060% | 16.0 | 4.48 |
|   Ambush not inherited | 14 | 2,060% | 9.0 | 2.83 |
|   half the afterimages miss | 14 | 2,060% | 9.0 | 2.83 |
|   stages multiply | 14 | 3,808% | 16.0 | 4.48 |
|   +50% Echoing cooldown recovery | 14 | 2,060% | 16.0 | 6.21 |
| Perfect Strike via weapon swap, F=8 | 10 | 1,528% | 6.0 | 1.88 |
|   + Deadeye, Ambush x2 | 14 | 1,528% | 16.0 | 3.86 |

The Ambush rows fold Eclipse into the echoed hit; Eclipse would help any host, so the Echoing-only gain is the
first two rows.

## Why one hit scales worse than Infernal Step (owner's "many buckets on one scaling thing")

The afterimage count is linear in max Frenzy and there is no loop that raises it within one hit. On a single hit,
Echoing's multiplier M applies to 1 of the n hits in each cooldown, so the sustained gain is (n - 1 + M) / n. With a
~3 s Worldcutter, n is about 4, so even M = 16 gives about x4.5. Infernal Step turns one "next Strike" into 2 + 3F
strikes over 10-20 s, so M covers the whole use (n = 1). The single-hit build only wins on:
- burst inside a short boss window (x8-16 in 3-4 s, no flame ramp);
- control: 3 s, aimed, no 10-15 s lock, so it survives the practical problems listed for Infernal Step;
- fewer unknowns: it doesn't depend on flame cap, Oro's stacking or cancelability.

Ways to raise the single-hit ceiling, in order of size: more Echoing cooldown recovery (cycle x4.5 -> x6.2 at +50%),
more max Frenzy (each charge +0.5 hit, x1.5 with Thrilling Chase), and stacking every "next Strike" empower on the
same hit.

## 1.0 tests (in order)

1. Afterimages of a channelled, staged Strike copy its stage count (Worldcutter at 3 stages). Decisive: if they copy
   stage 1, burst drops about x5.
2. Afterimages reach a single boss (where "additional locations" are). Test on a dummy with Worldcutter.
3. Afterimages inherit Ambush and other Empowers.
4. Worldcutter stage rule: x5.2 (sum) or x9.6 (product). Compare stage 1 and stage 3 tooltip numbers.
5. Thrilling Chase raises afterimage count.
6. Sanity: mace main hand + sword off-hand disables both skills (expected yes); Empower survives a weapon swap (only
   matters for Perfect Strike).
