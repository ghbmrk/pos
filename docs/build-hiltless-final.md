# Double-Hiltless Worldcutter: final shape and meta competitiveness

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUFvYzoLF7wJeTcMEewCBE5K): "Play this build out fully in terms of what it would
look like in final shape (tree, gear etc); final state meta competitiveness wrt offense + defense". Builds on
[build-hiltless-blood-loss.md](build-hiltless-blood-loss.md) (two Hiltless via Giant's Blood, Worldcutter as host),
[ascendancy-worldcutter.md](ascendancy-worldcutter.md) and [eclipse-cycle.md](eclipse-cycle.md). Numbers:
`python -m pos_pipeline.sim_hiltless_final`. Owner assumptions kept: a support adds Blood-Soaked consumption;
additive cloning (1 + 0.5A + 0.5S). Tooltip arithmetic on untested 1.0 content; the 1.0 passive tree is not public,
so tree distances come from the 0.5 tree in PoB-PoE2.

## Verdict

| axis | verdict | what decides it |
|---|---|---|
| Single-target bossing | **Meta par to far above meta**, only if Blood Loss persists. Reset on consume: below the 20M anchor (x0.4-0.5 at mirror gear). Decay with tau 4 s: about par (x0.9-1.2). No decay: x5-7. | Blood Loss lifetime (in-game test); the assumed consumer support existing at all |
| Burst / phase kills | Strong: one Echo-empowered release every ~13 s carries most of the damage, and it lands inside Eclipse | Afterimages and Shades reading Blood Loss |
| Mapping (Breach T15+) | **Below meta.** Damage is not the limit; one line cleave every ~1.8 s is. Passes the 20 s proxy gate, far from screen-clear builds | Worldcutter's own attack time |
| Defence | **Below meta.** Realistic life 4.1-5.7k, one pool, leech-only recovery, no life flasks. Survives the Arbiter's Forward Blast only at 80-85% fire resistance | Max fire resistance; never face-tank after a 16% payment |

Recommendation: build it only as the upgrade path the earlier docs set. Keep the rare-sword Worldcutter plan as the
league start; switch to two Hiltless when (1) a Blood-Soaked consumer is confirmed and (2) the decay test shows
tau of at least ~4 s. Below that the switch costs defence for a gain that does not clear the meta bar.

**Correction to the earlier sims.** They used 8,000 life. With Giant's Blood halving Strength life and 3% life
notables, a realistic final life is 4,100-5,700 (below), so the earlier x11 (tau 4) becomes about x7-9, and the
no-decay x72 becomes x45-58. Life is still the main scalar.

## Ascendancy: Deadeye (unchanged), with a new reason

The engine ratio barely depends on the afterimage count (x9.1 at A = 6, 12 or 14), because the rare-sword
comparison gains the same afterimages. Afterimages matter for **sustain**: at 6,500 life and tau 4 s,

| afterimages | uses/s | min / avg life |
|---|---|---|
| 0-4 | 0.17-0.53 | 30% / 42-48% (stalls at the attack floor) |
| 6 | 0.55 | 55% / 82% |
| 9 | 0.55 | 75% / 92% |
| 12 | 0.55 | 84% / 95% |

So the threshold is A >= 6 (4 Frenzy), not 12. Smith of Kitava (about 9) and Infiltrator (about 8) would also
sustain. Deadeye stays the pick because:

- It is the only one that reaches the 8-Frenzy cap every cast (14 afterimages), which carries the burst.
- **Smith's defence works against the engine.** "Physical damage taken as fire" would also apply to Hiltless's
  self-damage if that damage counts as damage taken, and only physical damage becomes Blood Loss: up to x0.75 on the
  added damage. Not checked in game; it is a reason not to rely on it.

Points (8): **Called Shots** (Sniper's Mark every 5 s), **Avidity** (50% extra Frenzy), **Thrilling Chase** (50%
doubled Frenzy benefit), **Bullseye** (10 Critical Weakness on Mark consume, which feeds Grim Bargain's Darkness
and so Eclipse uptime). Gathering Winds (Tailwind, lost when hit) is the alternative if defence is short. Mirage
Deadeye and the projectile nodes do nothing for a sword (Mirage requires Bows, Spears or Crossbows, poe2db).

## Passive tree (0.5 tree as a stand-in; ~123 points)

| block | nodes | approx. points | why |
|---|---|---|---|
| Keystone | **Giant's Blood** | 25 from the Ranger start (16 from Marauder) | two 2H swords; triples requirements (Hiltless 99 Str / 72 Dex), halves Strength life |
| Frenzy | Frenetic (+1 max Frenzy, 10% extra) | 12 | or take it as the amulet anoint (poe2db lists Frenetic as anointable) and save the points |
| Life and leech | Fortifying Blood (15% leech, 40% armour and evasion while leeching), Goring (3% life, 20% leech), Chakra of Life, Unbending, Behemoth (3% life each) | ~55 with the above | life is the damage scalar; leech amount only matters at the 10% instance cap |
| Damage | Fast Metabolism (40% damage while leeching, always on here), two-handed / physical / crit clusters | ~25 | crit drives Eclipse uptime (40% -> 100% crit is +32% total, eclipse-cycle.md) |
| Shades and Darkness | Dissimulation, Deceptive Coin (1.0 nodes, positions unknown) | ~15 | Shade count 5; the Shades carry x3.5 of the plan |

Greedy path on the 0.5 tree (Ranger start): Frenetic 12, Fortifying Blood +11, Goring +16, Chakra of Life +9, Fast
Metabolism +2, Unbending +13, Behemoth +5 = 68 points, plus Giant's Blood. The budget is tight: the 1.0 Shade and
Darkness nodes may not fit alongside Giant's Blood from the Ranger side. Re-run the path script on the 1.0 tree
(`/mnt/project-files/research/tree-notable-path.py`) the day it is published. **Skip Vaal Pact on the tree**
(Atziri's Acuity grants it) and **never take Mind Over Matter**: "All Damage is taken from Mana before Life" would
take the self-damage from mana, and only physical damage taken becomes Blood Loss.

Life budget (level 95, 250 Str, Giant's Blood, flat life on every slot):

| tree life | max life |
|---|---|
| +60% | 4,138 |
| +80% | 4,655 |
| +120% (most of the tree's 3% notables near the path) | 5,689 |

The whole 0.5 tree holds 625% increased life over 61 nodes, so +120% is already heavy. 6,500 needs life on top from
jewels or a unique; 8,000 is out of reach without a source not in the data.

## Gear by slot

| slot | item | key lines | notes |
|---|---|---|---|
| Weapon set 1, main | **Hiltless** (Arced Blade) | 99% inc phys, 12% AS, Blood-Soaked, 4-8 added per 10 Blood Loss, 8% life per attack | socket: Opiloti's Soul Core of Assault (50% extra Frenzy) |
| Weapon set 1, off | **Hiltless** | same | assumed: both copies' global lines stack; Worldcutter usable while dual wielding two 2H swords |
| Weapon set 2 | dagger for Shadow Assault (Golem Hunger if affordable) | Shades | swap only to make Shades; its +1 limit likely ends on swap back |
| Gloves | **Atziri's Acuity** | Vaal Pact, 10% phys leech, +100-150 life, Herald of the Royal Queen, 150-200% inc Armour (local) | Treefingers also grants Giant's Blood but would cost this slot: no |
| Helmet | rare | max life, resists, crit | |
| Body | rare armour/evasion base | max life, resists, max fire res if available | Atziri's armour is local to the gloves, so body armour is the real armour |
| Boots | rare | max life, move speed, resists | |
| Belt | rare | max life, resists, charm slots | |
| Amulet | rare | max life, Strength/Dex, crit; anoint Frenetic | |
| Rings x2 | rare | max life, resists, added phys to attacks | |
| Jewels | rare | % max life, crit, phys | |
| Life flask | none | Vaal Pact blocks all life recovery except leech | |
| Mana flask | yes | Worldcutter and Eclipse costs | |
| Charms | Thawing (freeze), Stone (stun), Ruby (fire) | Vaal Pact does not stop charms | Ruby is for the Arbiter fight |

## Skills and supports

| skill | role | supports |
|---|---|---|
| Worldcutter (Sand-Enhanced variant for the Sandstorm in maps) | main hit, Blood-Soaked consumer | **assumed consumer support** (owner), Overchannel, Brutality III, Heavy Swing, Close Combat II |
| Echoing Strikes | 2 + 1 per Frenzy afterimages, 12.8 s cooldown | Expert Planning if its stored use holds |
| Eclipse + Grim Bargain (60 Spirit) | Ambush on every attack, Shades never expire | |
| Shadow Assault (dagger set) | makes Shades | |
| Sniper's Mark (in Called Shots) | Frenzy on Mark consume | |
| Combat Frenzy (30 Spirit) | Frenzy on Freeze/Electrocute/Pin; needs a cold source on the sword | competes with Grim Bargain for Spirit |

Support names are 0.5 catalogue names; 1.0 tiers may differ. Heavy Swing's attack-speed cost is cheap here: speed
past the host rate only adds 16% payments.

## Offence vs the meta

Absolute DPS = plan %/s (Deadeye max-Frenzy with Shades, 15,876%/s) x Hiltless ratio x 0.8 (support slot, guess) x
damage per 100% attack hit. Damage per 100% is a judgement: 4.4k for good gear, 20k for mirror tier (the one-shot
doc judged 10-30k). Meta anchor: an off-meta 0.3 Crossbow Deadeye claims "20M+ DPS" on maxed pinnacles (author
claim, mobalytics). Uber kill time uses 22M life and 75% uptime.

| life | Blood Loss | x vs rare WC | DPS, good gear | DPS, mirror | uber kill (mirror) | vs 20M |
|---|---|---|---|---|---|---|
| 5,000 | reset on consume | x3.1 | 1.8M | 8.0M | 3.7 s | x0.4 |
| 5,000 | tau 4 s | x7.1 | 4.0M | 18.1M | 1.6 s | x0.9 |
| 5,000 | no decay (60 s avg) | x45 | 25M | 114M | 0.3 s | x5.7 |
| 6,500 | reset on consume | x4.0 | 2.2M | 10.0M | 2.9 s | x0.5 |
| 6,500 | tau 4 s | x9.1 | 5.1M | 23M | 1.3 s | x1.2 |
| 6,500 | no decay (60 s avg) | x58 | 33M | 148M | 0.2 s | x7.4 |

For scale: the rare-sword plan is 0.7M (good) to 3.2M (mirror). Without Shades (if Eclipse or Shade copies fail at
1.0), 6,500 life, tau 4: 1.5M to 6.6M. Sub-second kill times mean phase gates, not DPS, set the real kill time
([worldcutter-one-shot.md](worldcutter-one-shot.md)): expect one Echo window per phase, about 13 s apart.

Reading: the build's offence is a bet on one game rule. With persistent Blood Loss it is a brake-breaker in the
owner's sense (damage grows with fight length and life, linearly, without a cap found in the data). With reset on
consume it is a 10M-class build that pays 16% life per swing for it, which the meta does not need to beat.

### Owner assumption: Blood Loss works like Bleeding, on the player

Owner 2026-12-04 (cmsg_01RxGYnd78N9kMbbAJ5pWDhU43dxo4abHmsZHC48VcitpU): "Assume it works like bleeding but on player".
Base bleed duration is 5 s (PoB-PoE2 `Data/Misc.lua` BaseBleedingDuration). Two readings, both with no reset on
consume (the consumer consumes Blood-Soaked, not Blood Loss):

| reading | 5,000 life | 6,500 life | DPS at 6,500, mirror | vs 20M |
|---|---|---|---|---|
| each payment lasts 5 s, then drops off | x7.9 | x10.1 | 26M | x1.3 |
| total holds while paying, cleared 5 s after the last payment (20 s phase) | x14.7 | x18.9 | 48M | x2.4 |
| same, 60 s fight | x45 | x58 | 148M | x7.4 |

The first reading behaves like tau 5 s (Blood Loss held = payments in the last 5 s, about 0.44 x life). The second is
how enemy Blood Loss reads ("accumulated" while bleeding): Worldcutter pays every ~1.8 s, so the 5 s timer never runs
out in a fight and it behaves like no decay, resetting only in untargetable windows of 5 s or more. If PoE2's "only
the strongest Bleed applies" rule carried over to the player, Blood Loss would hold one payment: the reset row
(x3-4). Under this assumption the build is meta par (first reading) to well above meta (second).

## Defence vs the meta

| layer | state | note |
|---|---|---|
| Life pool | 4.1-5.7k, one pool | life stacking is also the damage scalar, so it gets full investment |
| Recovery | leech only, up to 20% life/s while hitting, 0 while not | stalls in untargetable phases; no flask fallback |
| Self-damage | 16% per Worldcutter use | life sits at 84-95% at A = 12; at A < 6 it falls to the 30% floor |
| Armour | body armour plus Fortifying Blood (+40% while leeching) | armour applies to hits; the self-damage is likely not a hit, so armour should not cut Blood Loss |
| Evasion | Dex base, Fortifying Blood, Tailwind if taken | does not touch the self-damage: a safe layer |
| Resistances | 75% cap; Deadeye has no max-res node | the Arbiter check below needs 80-85% fire |
| Control | Thawing and Stone charms | |

Arbiter of Ash Forward Blast: "around 3.5k including the Ignite" at 85% fire resistance (mobalytics guide, author
measurement). Scaled to other resistances against the worst-case pool (life x 84%, right after a payment):

| fire res | blast | 5,000 life (pool 4,200) | 6,500 life (pool 5,460) |
|---|---|---|---|
| 75% | 5,833 | dies | dies |
| 80% | 4,667 | dies | survives |
| 85% | 3,500 | survives | survives |

Uber hit sizes are not sourced (data/benchmarks.yaml), so the uber column is open. Meta defence is unsourced here
(poe.ninja build pages are blocked); as a judgement, top bossing builds run 2+ independent layers and a flask or
regeneration fallback, which this build gives up for Vaal Pact. Defensive anti-synergies to avoid: Mind Over Matter,
any "physical damage taken as" conversion, and "% less physical damage taken" that might apply to the self-damage
(each would cut Blood Loss).

## 1.0 tests that decide the build (in order)

1. A skill or support consumes Blood-Soaked (patch notes, then poe2db). No consumer: two Hiltless are worse than
   two rares.
2. Blood Loss decay (dummy, 1 minute): tau below ~4 s keeps the build under the meta bar.
3. Both Hiltless lines stack, and Worldcutter works while dual wielding two 2H swords; check for a dual-wield damage
   penalty on Worldcutter (PoB gives several heavy skills 30% less while dual wielding).
4. Self-damage interactions: armour, phys-taken-as conversions and Mind Over Matter vs Blood Loss gained.
5. Afterimages and Shades read Blood Loss, and afterimages do not pay the 8%.
6. Max fire resistance sources available to a Deadeye at 1.0.
