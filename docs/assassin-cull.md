# Assassin cull build: Reaper's Touch clear, Opening Blow + cull boss (1.0 leak)

Status: theorycraft on **leaked, unconfirmed** Assassin text (poe2db marks the Assassin page "not official, could be fake"; vaal.tools calls it an "Unconfirmed leak"). Owner instruction: assume it is true. Model: `tools/assassin/cull_model.py`. Fresh pass; earlier Worldcutter/Shade work was not used.

## Sourced facts

| Piece | Text | Source |
|---|---|---|
| Reaper's Touch (RT) | Max 100. Lose 1 "if able when Hitting a Normal or Magic target to give that Hit Culling Strike and infinite Culling Strike threshold". All lost after 10 s without gaining any. | owner screenshot; poe2db Reapers_Touch |
| Reaper's Touch node | 1 RT per Power of slain Rare/Unique; 15% more damage vs Unique | owner screenshot |
| Soul Collector | 1 Killstreak per Power of slain enemies | owner screenshot |
| Killstreak | permanent milestones per area; 8 s without a kill resets to highest milestone. 60: +20 RT once per area; 600: +5% inc crit/s to 40%, resets on crit; 800: 50% inc Opening Blow threshold; 1000: Culling Strike vs Unique, 100% inc threshold | owner screenshot; poe2db Killstreak |
| Monster Power | base ~1 (strong 2-3, weak 0.5) × rarity: Normal 1, Magic 2, Rare 5; Unique always 20 | poe2db Monster_Power |
| **Deathblow** (unique Doubled Gauntlets, L33) | "Gain 1 Reaper's Touch per Power of Slain Rare or Unique Enemies", "Culling Strike", 20-30 life and mana per kill | poe2db Reapers_Touch |
| **Redblade Banner** (unique tower shield) | "Enemies in your Presence count as having double Power" | poe2db Monster_Power |
| **Detonate Living** (spell, any weapon) | "Spend Runic Ward to cause a destabilising Hit against an enemy under the Culling Strike Threshold, making them violently explode." Explosion: 14.2% of the corpse's max life as physical at gem L20 (19% at L34), 2.6 m radius | poe2db Detonate_Living |
| **Killing Palm** (quarterstaff) | culls, then "additional dashing Strikes to other Cullable targets in range if your target was Culled"; Power Charge per kill | poe2db Killing_Palm |
| Culling Strike | Unique base threshold 5%; does not interact with DoT; some bosses can't be culled | Mobalytics guide, pre-1.0 (Sep 2025) |

**Undefined anywhere: Opening Blow.** No page defines it (poe2db has no Opening_Blow page). Soul Contracts, Prospero's Coins and Necrotic Poison are also undefined, so they are not modelled.

## Result

**The compounding part is the clear, not the boss.** Reaper's Touch makes every Normal/Magic enemy cullable at any life. That turns two cull-gated skills into general clear engines whose output does not depend on your damage:

1. **Detonate Living on any trash.** The skill only explodes enemies under the cull threshold; an RT hit has infinite threshold, so any Normal/Magic is a bomb. The explosion deals a share of *that monster's* max life. Monster life is the main thing T15+ juice scales, and it scales the bomb and the rare next to it alike, so casts per rare are constant however much life the map adds (model 2: 3-4 casts per rare at a ×4 damage multiplier). Other builds slow down as the map's life mods go up; this one does not. This is the brake that breaks: monster life stops being defence and becomes ammunition.
2. **Killing Palm chains through every Normal/Magic in range** for the same reason, granting a Power Charge per kill.

**RT supply is the binding limit, and two sourced items fix it.** Steady-state coverage at ~15 trash per rare (model 1):

| RT sources | RT per rare | per Unique | trash covered |
|---|---|---|---|
| Assassin node only | 5 | 20 | 33% |
| + Deathblow gloves | 10 | 40 | 67% |
| + Redblade Banner (double Power) | 20 | 80 | 100% |

Redblade also doubles Killstreak gain, so the 1000 milestone arrives at half the kills. It needs a one-hand weapon, which suits Detonate Living (a spell); Killing Palm needs a quarterstaff, so it loses the shield and runs at ~67% coverage.

**The boss plan is a bounded multiplier.** With cull vs Uniques at 10% (milestone) to 19% (milestone + Myris Uxor 100% + Cull the Hordes 40% + Bounty Hunter 25% + Hunting Companion 20%), plus 15% more vs Unique and an assumed Opening Blow, time to kill improves ×1.3-1.9 (model 3). It never compounds: cull and Opening Blow only remove the two ends of the life bar, and the middle still needs real damage. In a pinnacle arena (a separate area with no trash), Killstreak starts at 0, so the 1000-milestone cull is likely absent and only the 15% more remains.

## Build shape (recommendation)

- **Clear:** Detonate Living + Redblade Banner + Deathblow + Reaper's Touch node + Soul Collector. Target magic monsters next to rares; the cull kills the trash, the explosion damages the rare. Use no other AoE skill on trash: every hit on a Normal/Magic spends 1 RT whether it was needed or not.
- **Boss:** a separate single-target skill chosen on boss DPS alone, because clear no longer needs your damage. That frees the gear and passive budget for bosses and defence, which is the real value of this build.
- **Runic Ward** pays for Detonate Living (59 at L20). Its source for a Shadow is not yet checked.

## Decision-relevant unknowns (check at 1.0, in this order)

1. **Does an RT hit satisfy a skill's own "under the Culling Strike Threshold" check?** RT gives the *hit* infinite threshold. Detonate Living and Killing Palm may test the target before the hit. If they do, both engines fall back to the plain 30%/20% trash cull, and the build has no clear engine beyond ordinary damage. A 1-minute in-game test settles it.
2. Does Deathblow's RT gain stack with the Assassin node (2 per Power)? Both are "Gain 1 ... per Power", so stacking is the default reading.
3. Opening Blow semantics and base threshold. This changes the boss multiplier only inside ×1.3-1.9.
4. Whether any pinnacle arena (Arbiter of Ash) spawns trash. Without trash, there is no Killstreak or RT in the fight.
5. Magic-to-rare life ratio (assumed 2:5 of a normal monster). This sets casts per rare, not the scale invariance.

Lethal Venom is left out. Necrotic Poison is undefined, and "cannot inflict non-Necrotic Poison on targets with it" caps poison stacks on bosses, which works against a cull plan.
