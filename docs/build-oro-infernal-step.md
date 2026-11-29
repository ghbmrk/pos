# Build plan: Oro's Sacrifice Infernal Step + Echoing Strikes

Owner ask: cmsg_01RxGYnd78N9kMbbAJ5pWDhU8YitTiYSohyC5Z6G7yAeRh (a full gear set, ascendancy and required notables for
candidate 1 in [novel-1-0-interactions.md](novel-1-0-interactions.md)). **Untested.** Item and skill text comes from
poe2db's 1.0 pages. Passive notables come from the pinned 0.5 tree (601768b). The 1.0 tree is "a sweeping overhaul",
so the notable names below are placeholders for the effect they stand for: re-map them at the 1.0 repin. Knight node
names are poe2db's translated labels, and the point costs and connections between nodes are not public yet.

## Current baseline (owner, 2026-11-27 to 2026-11-29)

Owner decisions in the project thread supersede the Witchhunter recommendation below:
- **Ascendancy: Smith of Kitava** (owner: "this has weak defense otherwise"). Shades and Witchhunter both cut how many
  hits reach you; Smith cuts how big they are (Forged in Flame 90% max res, Molten Symbol 25% phys as fire, Flowing
  Metal armour vs elemental). Order: Forged in Flame, Molten Symbol, Flowing Metal, Kitavan Imprint (+60% Glory),
  Manifest Weapon last (its copy uses a weapon-type attack, not Oro's Infernal Step). Sim cost vs Witchhunter: -2% to
  -35% ([shade-decoy-infernal-step.md](shade-decoy-infernal-step.md)).
- **Weapons:** set 1 = two Oro's via Giant's Blood; set 2 = Golem Hunger + dagger for Shadow Assault (4 Shades).
- **Rejected for this build:** Oracle (damage only, no defence), Infernalist Demon Magus (self-buff spells buff the
  Magus), Knight/Squire variants (Caress or Conduit charge sharing can't raise max Frenzy; Squire-as-damage ~x5-15 is a
  fallback only if uses can't be cancelled), Blood Rage (Frenzy income isn't the bottleneck).
- **Tree route** (0.5 tree, Warrior start, ~120 points): Savagery, Frenetic, Fervour, Unbending, Heatproof, Tempered
  Defences, Knight of Tarcus, Bolstering Yell, Internal Bleeding, Resilient Soul, Singular Purpose, Molten Being, Prize
  of the Hunt, Strong Chin. Script: `/mnt/project-files/research/tree-notable-path.py`; re-run on the 1.0 tree.
- **Clear:** Infernal Step only if a use can be cancelled (keeps flames at max into bosses); otherwise Cyclone.
- **Open 1.0 tests, in order:** afterimage replay; flame cap/decay/arena carry; cancel; Shade copies Oro's skill and
  afterimages; boss targeting of Shades; Golem Hunger +1 limit after swapping back; Rage/Darkness shared bar
  (Battle Trance alone: Darkness caps at 30 or 38?).

## Engine in one line

Cast Infernal Step repeatedly to stack Sacrificial Flames (F). Each flame adds 3 strikes, 15% more damage and 12% extra
fire damage. At max F, Oro's makes a Frenzy Charge every second. Spend those charges on Echoing Strikes so one long cast
is copied by 2+charges afterimages.

## Ascendancy: Witchhunter (Mercenary), recommended (owner follow-up cmsg_01RxGYnd78N9kMbbAJ5pWDhUBfn16gkVQxdNXeL9QhwFju)

All 26 ascendancies were scored on this engine using 0.5 node text (Witchhunter is not on the reported 1.0 rework
list). Estimates, against the same gear:

| Ascendancy | What acts on this engine | Est. vs no ascendancy |
|---|---|---|
| **Witchhunter** | Witchbane: boss Concentration = 30% of its life, broken by 100% of damage dealt, and it doesn't regain while you keep hitting. No Mercy: up to 40% more damage from missing Concentration. Pitiless Killer: Culling Strike. Keyword: at 0 Concentration enemies have **50% less Cooldown Recovery Rate** | ×1.3 to 1.4 damage, and boss abilities come back up to half as often |
| Deadeye | Thrilling Chase: 50% chance to double the benefit of consuming Frenzy Charges (Echoing's +1 afterimage per charge); Avidity: 50% chance of an extra Frenzy; Tailwind: up to +20% skill speed, lost when hit | ×1.2 over Knight at 8 Frenzy |
| Amazon | Predatory Instinct: 50% more vs Open Weakness, but Weakness segments cover only 45% of boss life; In for the Kill: 40% skill speed then; Elemental Surges are projectile-only (useless here) | about ×1.35 |
| Knight | Empowered +20% inc, 15% more vs rare/unique, Squire as a decoy | about ×1.25 |
| Smith of Kitava | Defence only: fire res and armour applying to fire | ×1.0 (fixes the burn) |
| Warbringer | Anvil's Weight (break armour by 10% of hit damage, from any element) + Imploding Impacts (fully broken armour raises all hit damage taken, can go below 0) | unknown: the broken-armour magnitude isn't published; test at 1.0 |

**Why Witchhunter wins.** It is the only option that also attacks the build's main risk, being locked in a 10 s+ cast.
32+ hits per cast strip a boss's Concentration within the first ~30% of its life, and from then on the boss's
cooldown-gated attacks recover up to 50% slower while you take ×1.4 damage. Knight's appeal (the Squire) was
survival-by-decoy; Witchhunter gets more survival by slowing the boss itself.

**Picks (8 points):** Witchbane, No Mercy, Pitiless Killer, plus Weapon Master or Zealous Inquisition (clear). Skip
Obsessive Rituals: Sorcery Ward costs 50% of your armour, which Molten Tenet and the fire-burn plan rely on.

**Tests at 1.0:**
- Witchhunter text unchanged after the Mercenary rework.
- Concentration applies to uber bosses.
- How much 50% less cooldown recovery actually slows the uber Arbiter's slams.
- Whether the Deadeye doubling applies to Echoing's afterimage count (if yes, Deadeye closes most of the gap).

## Ascendancy alternative: Knight (Duelist)

| Pick | Node (poe2db 1.0 wording) | Why it is here |
|---|---|---|
| Minor | Empowered Attacks deal 20% increased damage | Echoing Strikes Empowers the next Strike; one Infernal Step cast is the whole 2+3F sequence (assumption to test) |
| Notable | Crusade node: "15% more damage when a rare or legendary enemy present, 15% less damage taken when surrounded" | Unconditional ×1.15 on bosses |
| Notable | Esteemed Mentor: Summon Squire | A second body that holds boss attention during the 10 s+ teleport lock; the Squire's gear is separate |
| Notable | Bannerlord, choose Vaal Standard | Revealed as "empowering attacks"; exact numbers unknown |
| Minors and filler | Companion damage / Armour and Evasion / Glory generation | Whatever the point layout forces |

Not picked: Righteous Bastion (Guard from blocking; a 2H sword has no shield block), Glorious Entrance (the chariot is
mobility; it adds nothing here).

**Other alternative: Smith of Kitava (Warrior), if the self-burn proves to be the limit.** It removes most of the 400F fire
self-hit:
- Tantalum Alloy: +75% fire res from the body armour.
- Flowing Metal: +50% of armour applies to elemental damage.
- Forged in Flame: max fire res mods also give max cold and lightning res.
- Kitavan Engraving: 15% life.

It gives up the Knight's ×1.15, the Empowered bonus and the Squire. Decision rule: at F=10 the burn is 4,000 fire once
every 10+ s, or about 1,000 after 75% res, which normal fire res already handles. So choose Smith only if the 1.0 flame
cap turns out high (F≥20) or flames decay quickly.

## Skills and supports

| Skill | Supports | Notes |
|---|---|---|
| Infernal Step (granted by Oro's, level 19) | Elemental Focus, Close Combat II (the teleport strikes land at point blank), Fire Attunement, Elemental Penetration (1.0, 30% pen), Vampirism (1.0, Strike-only) | Avoid Ferocity: it eats the Frenzy Charges that Echoing needs. Item-granted skills can be supported in the Skills Panel |
| Echoing Strikes (sword spell, 12.8 s cooldown) | cooldown recovery or duration support if available | Cast right before a high-F Infernal Step |
| Vaal Standard (Knight only) | – | Place it at the boss |
| Summon Squire (Knight only) | Squire gear set (see below) | Give it a taunt or defensive melee skill if one exists at 1.0 |
| Defensive aura or herald with spare Spirit | – | The Fallen Formation gives +60 Spirit |

Rotation:
1. Place the banner.
2. Ramp to max F with 3 to 5 short casts while pressure is low.
3. Wait for full Frenzy, which comes from Oro's at max F.
4. Cast Echoing Strikes, then one long Infernal Step.
5. Repeat when Echoing comes off cooldown, about once per cast.

## Diligence: does Echoing Strikes cover the whole Infernal Step sequence? (owner cmsg_01RxGYnd78N9kMbbAJ5pWDhUReQJLkN6QfevSzLjqD7Sin)

This is really two questions with different answers. (a) Is the whole multi-strike sequence one "use" that an
Empowerment applies to? (b) Does each afterimage replay the whole sequence?

**Primary text:**
- Infernal Step: "**When you use this Skill**, gain 1 Sacrificial Flame then take 400 Fire Damage per Sacrificial
  Flame" and "Teleports and Strikes 2 times, plus 3 additional times per Sacrificial Flame". The flame count and the
  burn are tied to a single use, and the extra strikes are described as part of that use. Its tags include Strike.
- Echoing Strikes: "Empower your **next Strike** to create afterimages that **use that same Strike** in additional
  locations". Unlike Unleash (the 0.5 spell-repeat buff), it has no exclusion clause. Unleash says:
  "Cannot Empower Skills with a Cooldown" (PoB act_int.lua).

**Precedents:**

| Precedent | What it shows | Source quality |
|---|---|---|
| PoE2 Flicker Strike: "Teleport to an enemy and Strike them. Consumes Power Charges to perform additional teleporting Strikes" | The same structure already ships: one use containing N teleport strikes, with the count set at use time. So "one use = N strikes" is an established engine construct, not a special case | Primary (PoB 0.5 data) |
| PoE2 Barrage: "Empowering your next Repeatable … Attack to Repeat multiple times. Consumes your Frenzy Charges on use to add additional repeats" | The same design family as Echoing (Frenzy in, copies out, "next" use). Barrage's Empowerment is consumed once and applies to all repeats of that use | Primary text; "applies to all repeats" is how repeats work by definition |
| PoE2 Empowered/warcry rules (keyword): Empowerment is counted per attack **use**, and Ancestrally Boosted attacks "count as being Empowered" | Empowerment attaches to the use, not to each hit | Primary (keyword text) |
| PoE1 Multistrike with exerted attacks: one exert covered all repeats of the attack | A long-standing GGG convention that a per-use buff covers every repeat within the use | Recall, not re-sourced |
| PoE2 devs gate degenerate copies explicitly: "Triggered Skills cannot be Ancestrally Boosted", Tasalio's "cannot be Ancestrally Boosted", Unleash's cooldown exclusion | When GGG anticipates a bad combo, they print an exclusion. Neither Echoing Strikes nor Infernal Step has one, which suggests it hasn't been anticipated, or is accepted | Primary |

**Verdict (judgement, not a fact):**
- (a) **Likely yes (~75%).** The whole sequence is one use, so the player's own Empowerment covers all 2+3F strikes.
  Effects that depend on this: Knight's Empowered +20%, Whispers' empowered extra chaos, and the "Empowered Attacks"
  notables.
- (b) **Uncertain (~50%).** An afterimage "uses that same Strike". If it reproduces the skill with the same stats, the
  strike count comes with it, because that count is a stat read at use time, like Flicker Strike's charge count. Two
  risks:
  - The afterimage sits "in additional locations", but Infernal Step moves the user by teleporting. A stationary
    afterimage might do only its first strike, or teleport on its own.
  - The flame count may be read from the player's buff rather than copied into the afterimage.

**Damage if (b) fails** (afterimages do one strike each): the Echoing bonus collapses from ×6 to (S + 0.5A)/S, where S
is strikes per cast and A is the number of afterimages. At F=10 with 8 Frenzy that is (32+5)/32 = **×1.16**.

| F=10, 8 Frenzy | Full replay | One strike per afterimage |
|---|---|---|
| Echoing bucket | ×6 | ×1.16 |
| Build total vs F=0 (before generic scaling) | ×33 | ×6.4 |

At ×6.4 the build is still an F-scaling build, but no longer exceptional. The Frenzy notables and Thrilling Chase
(Deadeye) stop mattering, and the plan should move those points into flame scaling and defence.

**Cheapest confirmation at 1.0:** at F≥3, cast Echoing then Infernal Step on a training dummy and count hits per
afterimage. Check the combat log or count the damage numbers. Do this before buying the second Oro's.

## Mapping vs bossing (owner cmsg_01RxGYnd78N9kMbbAJ5pWDhU7VXNqxcbxVCtQ6YRM9xQrL)

**Infernal Step clears, but you can't steer it.** It teleports between enemies, the same structure as Flicker Strike's
"additional teleporting Strikes on nearby enemies". So a 32-strike cast moves through a pack; it doesn't stay on one
target. Splash from Tribal Fury and Zealous Inquisition's explosions widen it. The problems are different ones:
- No steering or dodging for 10+ s.
- The flame count only ever rises per cast, so casts get longer and the burn grows. You can't stay low-F on purpose.
- Flame decay between packs is unknown.

**Recommendation: split the roles.** Estimate, untested.
- **Clear: Cyclone.** It requires dual swords or a two-hand sword, and Oro's qualifies, so there is no weapon swap.
  Supports: Fan the Flames (Wind skills; it triggers fire explosions on ignited targets, and Oro's ignites full-life
  enemies if that line survives at 1.0), Elemental Penetration, Close Combat.
- **Rares and bosses: ramp, then the long cast.** Ramp with 3 to 5 short Infernal Step casts, then Echoing Strikes and
  one long cast.
- Cyclone costs gem slots and mana only; the gear is unchanged.

## Add-on: Darkness / Eclipse as a second per-use multiplier (owner cmsg_01RxGYnd78N9kMbbAJ5pWDhU6TLKcJWzKXKERPA9ubgsod)

**Facts** (poe2db 1.0; see stealth-bank and brainstorm notes):
- An Ambush (an attack from Stealth) expends all Darkness for 3% more per point; default max 30.
- Eclipse: "Attacks count as being used from Stealth and expending maximum Darkness". It builds Glory by gaining
  Darkness, and drains after 4 s at an accelerating rate.
- Grim Bargain (60 Spirit): +5 Darkness on crit; skills count as consuming 10% more Darkness.
- Conceal: +10 Darkness on entering Stealth.
- The persistent "Shroud" Spell buff: Stealth after not using skills or being hit for a short time. No weapon needed.

**Interaction.** Darkness and Echoing Strikes are both counted per *use*, so the bonus at cast start covers the whole
2+3F sequence. It only needs to be active once per 12.8 s Echoing cycle. Eclipse's short, draining window is therefore
enough, and the decay problem from the stealth-bank analysis goes away.

| Variant | Multiplier on the cast (estimate) | Build total, F=10 / 8 Frenzy, before generic scaling |
|---|---|---|
| None | ×1 | ×33 |
| Default 30 max Darkness (Eclipse or a full bar from Stealth) | ×1.9 (×2.0 with Grim Bargain) | ×66 |
| Rage/Darkness shared-bar lever, if real (60–164 max) | ×2.8–5.9 | ×92–195 |

Witchhunter adds a further ×1.3 to ×1.4 on top of any row.

**Constraint: Darkness income without daggers.** Oro's has 5% crit, which gives Grim Bargain about 8 Darkness per
cycle. Two practical paths:
- **Stealth opener:** step out, let the Shroud buff restore Stealth (Conceal +10), then open the long cast from
  Stealth.
- **Eclipse:** needs its Glory requirement met from Darkness gains. The Glory cost and the Glory gained per Darkness
  are unpublished.

Shades also copy an ambushing melee attack (at 50% less), but creating them needs dagger skills on a weapon swap. They
carry the same replay uncertainty as the afterimages, so they are low priority.

**Tests:**
1. Does the Ambush or Eclipse bonus persist across all strikes of one Infernal Step use (~70%)?
2. Eclipse's Glory cost and Glory per Darkness.
3. How quickly the Shroud buff grants Stealth.
4. Whether Infernal Step's "Strike" counts as a melee Ambush (it is tagged Melee and Strike).

## Integrated architecture (owner cmsg_01RxGYnd78N9kMbbAJ5pWDhUCBTcYPZGdVWSFQhRkYTxgm)

Everything here is an estimate built on the hypotheses tested below; nothing is measured.

### Design principle

Most multipliers in this build are charged **per use** (Echoing afterimages, Eclipse/Ambush Darkness, Empowered
bonuses, Whispers' empowered chaos). The flame count F turns one use into a 10–20 s, 32+ strike sequence. So the build
is architected around one **cycle**: line up every per-use buff at the start of one long cast. The cast then generates
everything the next cycle needs.

### The cycle (~12.8 s, set by Echoing Strikes' cooldown)

| Step | Action | What it consumes | What it produces |
|---|---|---|---|
| 0 | Arrive with F at its cap (Infernal Step ramp casts), Frenzy full, Glory 100 | – | – |
| 1 | Eclipse (spell) | 100 Glory | Every attack counts as an Ambush expending max Darkness |
| 2 | Echoing Strikes (spell) | All Frenzy (8) | Next Strike gets 10 afterimages |
| 3 | Infernal Step, one long cast | 400F fire burn | 32 strikes × (player + 10 afterimages). Every strike carries Ambush ×2.0, Empowered bonuses and the F multipliers |
| 3a | During the cast: Concentration breaks within the first ~30% of boss life | – | No Mercy up to 40% more; boss cooldown recovery 50% slower; Culling at the end |
| 3b | During the cast: Oro's ×2 at max F | – | 2 Frenzy per second, so full again before Echoing is off cooldown |
| 3c | During the cast, after Eclipse has ended: crits | – | Grim Bargain +5 Darkness per crit. Darkness gained builds Glory for the next Eclipse (Glory can't build while Eclipse is active) |
| 4 | Cast ends: repeat from step 1 | – | – |

**The closed loop that makes it compound (step 3c).** With full replay, one cast is about 350 hits. At Oro's 5%
base crit that is about 18 crits, so +88 Darkness per cast if afterimage crits count as yours. So the long cast pays
for the next Eclipse by itself. Hit volume (driven by F and Frenzy) feeds Darkness, which feeds Glory, which feeds
Eclipse, which multiplies the next cast. Without full replay it is only 32 hits, about 2 crits and +8 Darkness: the
loop breaks, and you need crit gear or the Stealth opener (Conceal +10) instead.

**Self-burn neutralisation.** With 90% max fire res, the burn is 40F per cast. Molten Tenet recoups 10% of the fire
damage it prevents: 0.1 × 360F = 36F. Net cost is about 4F life per cast, so F can sit at its cap for free. Recoup
counting res-prevented damage is an assumption to test.

### Multiplier stack (per strike, F=10, vs unstacked Infernal Step on one Oro's)

| Layer | Factor | Depends on |
|---|---|---|
| Flames: 15% more and two Oro's 12% extra-fire lines (Giant's Blood) | ×8.5 (×5.5 with one Oro's) | Flame cap ≥10; two lines stack |
| Echoing afterimages, 8 Frenzy | ×6 | Afterimages replay the full sequence (~50%) |
| Eclipse Ambush at 30 max Darkness, Grim Bargain | ×2.0 | Ambush persists across the use (~70%) |
| Witchhunter (No Mercy, time-averaged) | ×1.35 | Concentration exists on ubers |
| **Core total** | **×137** | |
| Optional: Whispers of the Damned (dagger set; +42% extra chaos on 2 casts per curse, gain-as-extra is additive with Oro's) | ×1.12 | Dagger weapon swap |
| Optional: 3 Shades held by Eclipse (dagger set; each copies the ambushing melee use at 50% less, additive with afterimages) | ×1.25 | Shades replay the full sequence; ~3 s of setup inside the cycle |
| Optional: Rage/Darkness shared-bar lever (60–164 max Darkness) | ×1.4–3.0 on the Darkness layer | Unconfirmed shared bar |

The base-weapon handicap (Oro's at ~0.55× of a good rare) applies once, outside the stack.

### Failure ladder (decides what to buy first at 1.0)

| Outcome | Total |
|---|---|
| Everything holds | ×137 |
| Ambush doesn't persist across the use | ×69 |
| Afterimages do one strike each | ×26 (the Darkness loop also needs crit gear) |
| Both fail | ×13 (still a working F-scaling build: Witchhunter + two Oro's) |

Time-domain check: [sim-oro-infernal-step.md](sim-oro-infernal-step.md) roughly halves these totals once boss
mechanics and ramp time are modelled, and reorders the tests.

Order of commitment:
1. Test the flame cap.
2. Test afterimage replay. If it fails, drop the Frenzy notables and skip Eclipse; spend those points on defence.
3. Test Ambush persistence.
4. Only then buy the second Oro's and the dagger swap.

### Gear and passive changes vs the base plan

- **Add crit chance** (jewels, amulet, rings). Crit no longer feeds damage here; it feeds Darkness. About 5–10% is
  enough if replay holds.
- **Int for Eclipse** (51). Giant's Blood triples weapon requirements: Oro's needs 186 Str / 132 Dex. A dagger on the
  swap set is also tripled.
- **Max fire res to 90** is the cheapest survival lever, because it makes the burn and recoup net-neutral.
- **Weapon set 2 (optional tier):** a dagger for Whispers of the Damned and Shadow Assault (Shades). Weapon swaps are
  allowed; whether Shades persist across a swap is a 1.0 test.

## Gear (player)

| Slot | Item | Key stats |
|---|---|---|
| Weapon (2H) | **Oro's Sacrifice** (Twilight Longsword) | Fixed. "No Physical Damage", 248-384 fire, 21% attack speed, 12% extra fire per flame, Frenzy at max flames. Phys-based mods do nothing here |
| Body | Rare armour/evasion body, or **The Fallen Formation** | Fallen Formation: +60 Spirit, and allies in your Presence (the Squire) gain 22% of your armour and evasion. Rare: life, fire res, armour |
| Belt | **Molten Tenet** (Plate Belt, new) | +42% fire res, +45% of armour also applies to fire, 10% of fire damage prevented recouped as life. Makes the self-burn partly heal you |
| Helmet | Rare | Life, fire/all res, armour; Stun Threshold (you can't dodge during the lock) |
| Gloves | Rare | Attack speed, life, res; added fire to attacks |
| Boots | Rare | Movement speed, life, res |
| Amulet | Rare | +max Frenzy Charge if it rolls, % gain-as-extra fire, attack speed, life |
| Rings (2) | Rare | Fire res overcap and max fire res, attack speed, gain-as-extra fire/cold |
| Jewels | Rare (about 60 sockets reported for 1.0, secondary source) | Fire damage, attack speed, life %, armour applies to fire |
| Charms and flasks | Fire-res / thawing charm equivalents; life flask | Cover the post-cast window |
| Forgemark / Bloodmark (league crafting) | Reforge one weak suffix on the belt or amulet | The mod pool is not public; check at 1.0 |

Targets for the no-death floor (estimates):
- Fire res at 90 max if achievable (a mods are needed for that).
- Cold and lightning res 75.
- Life about 5k or more.
- Armour high enough that Molten Tenet's 45% matters.

## Weapon base damage and Giant's Blood (owner follow-up cmsg_01RxGYnd78N9kMbbAJ5pWDhUU5i9J7grYfcynBBXautA4N)

**Oro's is a weak base, and the build is a flat multiplier on it.** All figures are estimates. The 2H flat phys tier is
assumed to be about twice the 1H tier, which is in the pin.

| Weapon | Avg hit | APS | DPS index |
|---|---|---|---|
| Oro's Sacrifice: 248-384 fire, 21% speed, quality doesn't touch fire | 316 | 1.51 | 477 |
| Good endgame rare Ultra Greatsword: 175% phys, mid flat, +20% quality, 20% speed | ~518 | ~1.56 | ~808 |
| Top rare: T1 flat, 179% phys | ~618 | ~1.63 | ~1,000 |

So Oro's base is about **0.5 to 0.6×** a good rare. Its per-flame line (×2.2 at F=10) has to cover that gap first.
Phys-based "gain as extra" (Cremating Cries and similar) does nothing on it, because the sword has no physical damage.

**Giant's Blood options.** The keystone lets you wield a 2H sword in one hand, so a second 2H weapon goes in the
off-hand. This assumes dual-wield attacks alternate weapons. Oro's per-flame line has no "with this weapon" wording, so
it is treated as global (assumption).

| Setup at F=10 | Base | Per-flame extra fire | Index vs Oro's + shield |
|---|---|---|---|
| A. Oro's + shield (no keystone) | 477 | 1+1.2 | ×1.00 |
| B. **Oro's + Oro's** (Giant's Blood) | 477 | 1+2.4 if both lines stack | **×1.55** (×1.38 at F=5, ×1.71 at F=20) |
| C. Oro's + good rare 2H sword, alternating | ~640 average | 1+1.2 | ×1.35, plus phys-based extras on the rare's hits |

**Recommendation: B.**
- Two per-flame lines multiply the scaled quantity instead of the base, so the gain grows with F.
- Frenzy generation also doubles to 2 per second, so Echoing Strikes is ready sooner.

Choose C only if two copies of the same unique don't stack, or if a dual-wielded Infernal Step uses only the main hand.
Costs of the keystone:
- Attribute requirements triple: 186 Str and 132 Dex for Oro's.
- Inherent life from Strength is halved (roughly 150 to 200 life).
- No shield, so A's block, the Knight's Righteous Bastion and Redblade Banner are lost.

Tests at 1.0:
1. Does a 2H sword in the off-hand satisfy "Requires: Two Hand Sword"?
2. Do Infernal Step strikes alternate weapons?
3. Do two "12% per flame" lines stack?
4. Do two granted copies of Infernal Step share one flame counter?

Other base fixes, which apply to any setup:
- Flat added fire to attacks on gloves, rings and jewels. Flat added damage matters more on a weak base.
- Fire Attunement.
- Fire Mastery (+1 gem level, which raises the 227% effectiveness).

## Gear (Squire, Knight variant only)

The Squire is used for survival and aggro, not damage:
- Heavy armour with life rolls.
- Any one-handed weapon and shield for block.
- Fallen Formation on the player adds 22% of the player's armour to it.

Earlier exports measured Squire damage at 1 to 9%, so don't spend currency on its weapon.

## Passive notables (0.5 names, mapped to effect)

Offence. Many of these are on the Empowered and "gain as extra" axes, because Echoing makes the whole sequence
Empowered:
- Empowered damage: Internal Bleeding (30% inc Empowered), Bolstering Yell (30% inc Empowered), Explosive Empowerment
  (20%).
- Extra damage: Hail (Empowered gain 16% as extra cold), Volcanic Skin (8% extra fire, +20% fire res), Molten Being
  (5% extra fire), Cremation (18% fire pen, 6% ele as extra fire).
- Damage: Heavy Blade, Ripping Blade, Stance Breaker (25% sword damage each); Singular Purpose and Overwhelm (40% 2H
  damage, -5% attack speed); Blazing Arms; Giantslayer (25% vs rare/unique); Serrated Edges (30% attack vs
  rare/unique).
- Speed: Rapid Strike (8% melee attack speed), Sharp Sight.

Frenzy Charges set the number of afterimages (2 + charges at 50% less damage):
- Fervour (+2), Frenetic (+1), Savagery (+1), Prize of the Hunt (+1). That is 3 + 5 = 8 max charges, which gives 10
  afterimages and **×6** instead of ×3.5. This is the biggest single tree lever.

Defence:
- Heatproof (+30% armour applies to fire), Tempered Defences, Knight of Tarcus (+20% armour vs elemental, Glory).
- Resilient Soul (5% recoup), Thickened Arteries (0.5% regen).
- Unbending and Strong Chin (Stun Threshold).
- Trusted Partner (5% of hit damage taken from the Squire first).

Skip: crit. Crit chance was reportedly removed from the 1.0 tree (secondary source), and Oro's base crit is 5%.

## Expected numbers (estimates, before generic scaling)

| F | Strikes per cast | Per-strike multiplier vs F=0 | With Echoing at 8 Frenzy |
|---|---|---|---|
| 5 | 17 | ×2.8 | ×16.8 |
| 10 | 32 | ×5.5 | ×33 |
| 20 | 62 | ×13.6 | ×82 |

## Must-check at 1.0 before investing

1. Sacrificial Flame cap and decay.
2. Whether afterimages repeat the whole 2+3F sequence.
3. Whether a cast can be cancelled by dodge roll; this decides uber viability.
4. Whether the whole cast counts as Empowered.
5. Whether Infernal Step accepts supports.
6. Whether its gem level 19 requires character level 84 to use.
7. The Knight point layout.
8. Price: Oro's is new; guess 1 to 5 divines in week 1 and under 1 after about 2 weeks unless drop-restricted.
