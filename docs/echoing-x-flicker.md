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

## Meta-competitive version (owner 2026-12-04: assume afterimages are perfect copies)

Assumption given by the owner: each afterimage repeats the whole Flicker use, with the same consumed and counted
Power Charges (reading (a)). Everything else below is sourced from poe2db (fetched 2026-12-04) or marked inference.
The meta anchor is the published Flicker Strike Invoker (maxroll guide, EA patch, read 2026-12-04): Invoker
(Grace / Protect me from Harm / Sunder / Blizzard), Combat Frenzy + Resonance for Power Charges, max 7 Power,
Perpetual Charge + quality, Herald of Ice, Atziri's Disdain, evasion/ES body (600 evasion, 240 ES), all resistances
including chaos capped at 75%. The guide gives no DPS numbers, so the comparison below is relative to that build.

### Choice of chassis: Invoker, not Deadeye (recommendation)

| | Invoker + Echoing | Deadeye + Echoing |
|---|---|---|
| Afterimages at F=8 (Heightened on Echoing) | 2 + 1.2 x 8 = 11.6 | 2 + 1.6 x 8 = 14.8 (Thrilling Chase) |
| Echo factor 1 + 0.5A | 6.8 | 8.4 |
| Other offence | Sunder: crits ignore non-negative elemental res; +10% cold/lightning as extra | Avidity (Frenzy refill) |
| Defence | Protect me from Harm (evasion counts for armour PDR); Spirit from body armour | Tailwind (lost on hit) |

Deadeye's edge is x1.24 on damage. Sunder alone plausibly matches that against resistant bosses once damage is
largely cold/lightning (inference: depends on boss resistances at 1.0), and Invoker keeps the meta defence. So the
competitive version is the meta Invoker chassis with Echoing added, not a new chassis.

### The one structural change: drop Resonance

The meta build uses Resonance (keystone: Gain Power Charges instead of Frenzy, Frenzy instead of Endurance,
Endurance instead of Power) so Combat Frenzy feeds Power. Echoing needs Frenzy, so Resonance goes and both pools
need their own income:
- Frenzy (8 per Echoing cast): Combat Frenzy (Frenzy on Freeze/Electrocute/Pin, once per ~6-7 s), Eternal Fervour
  (timeless-jewel small node: 10% chance to gain a Frenzy Charge on Hit; Flicker lands ~20 hits per use, more if
  afterimage hits count as yours, which a perfect copy implies), Valako's Roar charm, Frenetic (10% extra).
- Power (7 per Flicker): Lingering Illusion (dodge-roll copies drop Remnants granting a Power Charge, 28-76% chance
  of an extra), Eternal Subjugation (15% Power on crit, same timeless jewel family), Breath of the Mountains charm,
  Thirst for Power (25% extra), Lust for Power (10% extra). Flicker cannot gain Power during its own use.
- Serpent's Egg (amulet): "Gain an additional Charge when you gain a Charge" doubles both pools' income. It is
  optional in the meta build; here it is core.

### Full layout

- Weapon set 1: any low-requirement sword; skill bar: Echoing Strikes (Heightened Charges, Perpetual Charge).
- Weapon set 2: best rare physical/crit quarterstaff (Duality is the unique option). Flicker Strike: Heightened
  Charges, Perpetual Charge, Close Combat I, Brutality or an elemental-conversion support to suit Sunder, plus the
  meta's damage supports. Herald of Ice / Herald of Thunder as in the meta build.
- Spirit (Grace scales Spirit from body evasion/ES): Herald of Ice, Ghost Dance (ES from evasion on hit),
  Lingering Illusion (Power income and decoys), Wind Dancer if Spirit allows. Combat Frenzy for Frenzy.
- Tree: meta Invoker tree minus Resonance, plus Fervour (+2 Frenzy), Overflowing Power (+2 Power), One with the
  Storm (+1 counted Power on quarterstaff skills), Thirst for Power, and Cooldown Recovery notables near the path
  (Temporal Mastery 16%, Multitasking 12%, Forthcoming 10%). Tree positions are not verified against the 1.0 tree.
- Gear: Atziri's Disdain helmet (as meta), evasion/ES body, Serpent's Egg amulet, Powertread boots (+1 Power, crit
  damage per Power) or rare boots with movement speed and resistances, resistances incl. chaos to 75%.

### Offence vs the meta Flicker Invoker

Charges: F=8, P=7, One with the Storm makes Flicker count 8; Heightened Charges on Flicker.
- Flicker strikes per use: 1 + 2 x 1.2 x 8 = 20.2 (meta with same charges: 17 without Heightened).
- Echoed use: 20.2 x 6.8 = ~137 strike-equivalents = x6.8 burst over the same build's normal use.
- Sustained: one echoed use per ~9.5 s (12.8 s with ~35% increased Cooldown Recovery Rate). Each cycle also pays the
  0.8 s cast and two swaps (~1.3 s, ~13% of the cycle; swap time is inference). With 4 Flicker uses per cycle:
  (3 + 6.8) / 4 x 0.87 = ~x2.1 sustained over the meta build, x6.8 for the burst that kills rares and boss phases.

### Defence vs the meta Flicker Invoker

Kept: Protect me from Harm, evasion/ES hybrid, Atziri's Disdain, Ghost Dance, capped resistances, Freeze via
Blizzard + Herald of Ice (a frozen boss deals no damage). Added: Lingering Illusion decoys on every dodge roll.
Lost or new risk:
- Serpent's Egg takes the amulet slot (resistance/attribute budget moves to other slots).
- A ~1.3 s window every cycle (Echoing cast + swaps) where the player is not teleporting; inference: dodge-roll
  during swap if the game allows it.
- Teleporting into packs is the meta build's own risk, unchanged; the meta guide notes it "can be overwhelmed in
  high-level maps".
Net: same defence tier as the meta build, minus one amulet slot and a short cast window.

### Verdict under the owner's assumption

Meta competitive: yes on paper. It is the meta Flicker Invoker with x6.8 burst and ~x2.1 sustained damage at about
the same defence. Remaining gates: test 1 (Empower survives the swap to a quarterstaff) and the charge income tests
(Frenzy 8 per ~9.5 s and Power 7 per ~2.5 s without Resonance). If Empower does not survive the swap, no version of
this build exists.

## In practice: Deadeye version (owner 2026-12-04)

Owner inputs this round: Deadeye with defence from tree and gear; Called Shots + Sniper's Mark instead of Tailwind;
crit chance removed from the tree at 1.0 (crit damage stays); Blood Rage for Frenzy. Afterimages assumed perfect
copies. Model: `pos_pipeline/sim_flicker_echo.py` (expected-value time-step; assumptions listed in its header).

### Sourced additions (poe2db, 2026-12-04)

- Called Shots (Deadeye): applies the socketed Mark to a nearby unmarked enemy every 5 s; consumed Marks are
  re-applied to another enemy within 3 m, at most once every few seconds.
- Sniper's Mark: 6 s cooldown, limit 1; next Critical Hit consumes it, deals extra damage (38-77% increased crit damage
  bonus) and grants a Frenzy Charge. Quality: marked enemy deals up to 10% less damage.
- Blood Rage (1.0): 8.7 s cooldown, costs 19 Life, consumes all Rage, 5% Surpassing chance per Rage to gain a Frenzy
  Charge (150% at 30 Rage). Requires 51 Str, 51 Dex.
- Charge Profusion II: 30% chance for an additional Charge, 15% for an additional random-type Charge.
- Lingering Illusion: dodge roll leaves a copy; if an enemy destroys it, it drops a Remnant granting a Power Charge
  (28-76% chance of an extra Remnant).

### Key finding: a full Flicker use is long

Flicker's first strike runs at 50% of base attack speed; extra strikes at 285% more. With a staff at ~1.96 attacks/s
(assumed), a full use (1 + 2.4 x 8 = 20 strikes) takes ~6 s. So a ~9.5 s Echoing cycle holds only one or two full uses,
and the echoed one carries ~90-99% of the damage. This makes Echoing worth more than the earlier x2.1 sustained
estimate (which assumed 4 uses per cycle).

### Sim results (120 s fight, strike-equivalents per second)

| Case | x same build without Echoing | Echo share | Downtime |
|---|---|---|---|
| Boss, greedy Flicker | x3.3 | 91% | 12% |
| Boss, hold Power for the echoed use | x4.0 | 99% | 17% |
| Boss, hold, Blood Rage first instead of last | x4.1 | 99% | 17% |
| Boss, hold, 0.6 s weapon swap | x4.0 | 100% | 25% |
| Boss, hold, boss destroys only 20% of illusions | x2.4 | 100% | 12% |
| Map | x3.8 | 91% | 12% |

Readings:
- Holding Power for the echoed use beats spending it (x4.0 vs x3.3) on bosses.
- Blood Rage order hardly matters on bosses: while waiting for Power, filler hits refill Rage before the echoed use.
  Cast it whenever it is up and Frenzy is below max; "last" only matters in fast map cycles.
- Swap speed changes risk, not damage.
- Power income is the lever: if bosses ignore the illusions, damage falls to x2.4. Second Power source worth buying.

### Setup

- Weapon set 1 (any cheap sword): Echoing Strikes + Heightened Charges + Perpetual Charge. Bind to set 1 so pressing it
  swaps automatically (inference: PoE2 weapon-set skill binding).
- Weapon set 2 (best rare physical quarterstaff): Flicker Strike + Heightened Charges + Perpetual Charge + Close Combat
  + physical damage supports. Filler: a cheap quarterstaff attack (no Power use) for holding charges.
- No weapon requirement: Blood Rage (+ Charge Profusion II), Called Shots with Sniper's Mark (+ Charge Profusion II).
- Spirit: Lingering Illusion (main Power source), Ghost Dance, Herald of Ice if Spirit allows. Combat Frenzy dropped
  (Blood Rage + Mark cover Frenzy, ~12 per cycle vs 8 needed).
- Gear: Serpent's Egg (core for Power), Powertread boots (+1 Power), evasion/ES body, Atziri's Disdain, chaos res,
  a Rage-on-melee-hit source (needed for Blood Rage; source on the 1.0 tree not yet located).
- Tree: Fervour, Overflowing Power, One with the Storm, Thirst for Power, Lust for Power, crit damage notables,
  Cooldown Recovery (~35%), evasion/deflection/ES and life. Ranger pathing to staff and Power nodes unverified.
- Ascendancy order (recommendation): Called Shots (Frenzy engine), Thrilling Chase, Avidity, Bullseye.

### Boss rotation

1. Opening: Blood Rage (banks Frenzy at fight start), Echoing (sword), swap, Flicker with full Power.
2. Loop (~9.5 s): dodge-roll toward the boss for illusions while filler-attacking; Called Shots marks every ~5-6 s.
   When Echoing is ready and Power is full: Echoing, swap, Flicker. Blood Rage whenever ready and Frenzy is not full.
3. Phase gates: hold Echoing until the boss is targetable; the 10 s Empower window allows a dodge before the Flicker.
4. Danger: the ~1.6 s Echoing + swap window and the ~6 s Flicker sequence in melee range. Dodge-roll cancels the
   sequence (untested whether it keeps the Empower).

### Map rotation

- Frenzy stays full (Marks chain through packs). Use Echoing on every rare or dense pack as it comes up; spam Flicker
  otherwise. Swap and cast between packs.

### Levelling (inference)

- Flicker is Tier 13 (level 52); Echoing Tier 9. Level with quarterstaff skills, add Echoing + a sword at ~52 when both
  are available. Called Shots/Thrilling Chase come with the 2nd/3rd ascension.

### Fallbacks

- Empower does not survive the swap: the pairing is dead; play plain Flicker Deadeye/Invoker.
- Afterimages copy only one strike: ~x1.3; drop Echoing and the sword set.
- Illusions rarely destroyed on bosses: add a second Power source (Breath of the Mountains charm, Power on Critical Hit
  on gear) or accept ~x2.4.

### In-game tests, in order

1. Echoing (sword), swap, Flicker: afterimages appear?
2. F=0, P=1 on a dummy: 9 hits = perfect copy.
3. Lone-target repeats (forum report says yes, pre-1.0).
4. Time a full P=7 Flicker use (model assumes ~6 s).
5. Do bosses destroy Lingering Illusion copies (Power income)?
6. Called Shots re-application rate vs Sniper's Mark's 6 s cooldown.

## Cold-start version (owner 2026-12-04: "sometimes there isn't a bankable run up")

Goal: full burst on a boss entered with zero Frenzy and Power, no help from the boss beyond being hittable.

### Sourced pieces (poe2db, 2026-12-04)

- Eternal Rage (Spirit gem, Tier 14): "you constantly regenerate Rage", 3.5-5 Rage per second (L14-L20), reserves
  100 Spirit, 103-157 Str, must be active in both weapon sets.
- Max Rage notables: Anger Management +15, Battle Trance +8, Unforgiving +4 (default max 30 -> 57).
- Blood Rage: consume all Rage, 5% Surpassing chance per Rage to gain a Frenzy Charge (285% at 57 Rage).
- Siphoning Strike (quarterstaff Strike, Tier 7): dash and Strike; if the target is Shocked, consume the Shock to
  release a shockwave and grant a Power Charge. Its own hits never Shock.
- Invoker: "I am the Thunder" (10% of damage as extra lightning; 25% chance on Shock to create Shocked Ground) and
  Grace (Spirit from body armour evasion/ES).
- Trap: Redflare Conduit ("Gain a Power Charge every second if you haven't lost Power Charges recently") also
  "Lose all Power Charges on reaching maximum"; with Serpent's Egg it wipes at max. Avoid.

### Mechanism

- Frenzy from zero, instantly: Eternal Rage keeps Rage full out of combat. At engage, Blood Rage at 57 Rage =
  2.85 Frenzy gains x Serpent's Egg (2) x Charge Profusion II (1.35) = ~7.7, i.e. ~8 Frenzy in one 0.3 s cast.
  No boss interaction needed. (Primal Hunger would double max Rage but removes Rage's damage; not needed.)
- Power from zero, in ~2 s: shock the boss with any non-Strike lightning hit (weapon lightning via I am the Thunder),
  then Siphoning Strike: ~1 x 2 (Egg) x 1.35 (Profusion) x 1.25 (Thirst for Power) = ~3.4 Power each. Two
  Shock + Siphon pairs = ~7 Power.
- Order matters: Siphoning Strike is a Strike, so it would spend Echoing's Empower. Build Power first, then Echoing.

### Cold opener (Invoker, estimate)

| t (s) | Action | State |
|---|---|---|
| 0.0 | Blood Rage | F 8, Rage 0 |
| 0.3-2.3 | Shock + Siphoning Strike, twice (staff set) | P ~7 |
| 2.3-3.6 | swap, Echoing (0.8 s), swap | Empower (10 afterimages at F 8) |
| 3.6-9.6 | Flicker with P 7 | ~20 strikes x 6.8 echo |

- Burst starts ~3.6 s after engage (banked opener: ~1.3 s; previous cold estimate: 8-12 s to the first full echo).
- Size: 20.2 x 6.8 = ~137 strike-equivalents, plus Rage regrown by then (5/s x ~3.5 s = ~17 Rage, ~+17%):
  ~160 vs ~220 for a banked Deadeye opener and ~2 for the old cold opener.

### Build changes from the in-practice version

- Chassis: Invoker (Grace pays for Eternal Rage's 100 Spirit; I am the Thunder supplies Shock). Amazon keeps x1.5 vs
  rares/uniques but needs ~100 Spirit from gear; Deadeye loses Shock and Spirit. Recommendation: Invoker.
- Spirit: Eternal Rage 100 + Ghost Dance 30 + Herald of Thunder 30 (if Spirit allows); Lingering Illusion optional.
- Skills: + Siphoning Strike (staff set, Charge Profusion II), + Blood Rage (Charge Profusion II), Echoing, Flicker.
- Tree: + Anger Management, Battle Trance, Unforgiving, Strength for Eternal Rage (103 at L14, 157 at L20).
- Gear: Serpent's Egg stays core; lightning added damage helps Shock.

### Gates (tests)

1. Eternal Rage keeps Rage full outside combat (text says constant; check inherent Rage loss).
2. Blood Rage at 57 Rage gives ~8 Frenzy with Serpent's Egg + Charge Profusion II (count it).
3. Can a pinnacle boss be Shocked by weapon lightning on the first hits? If not, Power from zero falls back to
   Lingering Illusion (~3-5 s slower).
4. Does Siphoning Strike consume Echoing's Empower if used after it (expected yes, so keep the order).

## Squire + charge sharing (owner 2026-12-05)

### Sourced (poe2db, fetched 2026-12-05)

- Knight (Duelist): Esteemed Mentor grants Summon Squire; Leaf the Crusade: 15% more damage when a Rare or Unique enemy
  is in your Presence (15% less damage taken when surrounded); minor: Empowered Attacks 20% increased damage;
  Bannerlord, Honourbound, Righteous Bastion, Glorious Entrance as before.
- Summon Squire: reviving Companion; uses socketed Skills; "Can only use Non-Talisman Melee Martial Weapons";
  "Can only use Melee Attacks, Warcries and Marks"; 20% more damage per different Skill used in the past 8 s.
- Lochtonial Caress (gloves): "Share Charges with Allies in your Presence". Fists of Stone version (Martial Artist):
  5-10% chance on Hit to grant each charge type to Allies in your Presence.
- Project memory (owner screenshot, 2026-11-23): Squire has weapon, off-hand, helmet, body, gloves, boots; no
  jewellery, so no Serpent's Egg on the Squire.

### The unlock: the Squire's Strikes don't spend the player's Empower

The cold opener's slow step was Power: Siphoning Strike is a Strike, so the player had to build Power before casting
Echoing (~2 s). A Squire with a quarterstaff can use Siphoning Strike (a Melee Attack) while wearing Lochtonial Caress:
- Squire gains a Power Charge per Shock consumed -> shared to the player (inference: a shared gain counts as the
  player gaining a charge, so Serpent's Egg and Thirst for Power apply: ~1 x 1.35 Profusion x 2 x 1.25 = ~3.4).
- Runs in parallel from t = 0, so the player goes straight to Blood Rage -> Echoing -> swap -> Flicker.
- The Squire can also carry Sniper's Mark (a Mark): the player's crits consume it; the Frenzy goes to the Mark's
  owner and is shared back (inference).

### Cold opener with a Squire (estimate)

| t (s) | Player | Squire |
|---|---|---|
| 0.0-0.3 | Blood Rage: ~8 Frenzy | Shock, then Siphoning Strike |
| 0.3-1.4 | Echoing, swaps | second Siphoning Strike: Power ~7 by ~1.5-2 s |
| ~1.5-2 | Flicker, P 7 | keeps striking (20% more per different skill) |

Burst start ~1.5-2 s from zero charges (Invoker cold version ~3.6 s; banked opener ~1.3 s).

### Wildcard: Caress on both actors

If the player also wears Lochtonial Caress, a gain on either actor is shared to the other. If a shared gain can be
shared again, one gain fills both pools to max instantly (and Serpent's Egg doubles each pass on the player). Most
likely the game blocks re-sharing; it is a one-minute test and the highest-ceiling item in this section:
equip Caress on both, gain one Power Charge, count charges on both.

### Costs vs the Invoker cold version

- Knight replaces Invoker: lose Grace (Spirit from armour) and I am the Thunder (Shock). Shock must come from the
  Squire's lightning weapon or the player's gear. Eternal Rage (100 Spirit) + Summon Squire must fit in base Spirit.
- Echo factor stays 6.8 (no Thrilling Chase); Leaf the Crusade adds x1.15 on bosses; Empowered Attack 20% increased
  applies if Echoing's Empower counts as an Empowered Attack (inference).
- Squire must be alive and in Presence when the fight starts; one glove slot goes to Caress.

### Tests

1. Squire wearing Caress: does a Squire Power Charge gain appear on the player? Does Serpent's Egg double it?
2. Caress on both: does one gain loop to max?
3. Squire Siphoning Strike consumes Shock from the player's hits.
4. Squire's Sniper's Mark consumed by the player's crit: whose Frenzy?
