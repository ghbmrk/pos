# Ako's bells at the limit vs the current build, and the three sword uniques

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhU4T2TScChrgRHbtDyyA1A8V): "Take this to the limit and compare with current
build; also compare infernal step vs tear reality vs siege sands from uniques in current". Numbers:
`python -m pos_pipeline.sim_compare`. All of it is 1.0 tooltip arithmetic and untested. It follows on from
[ako-bells-x-copies.md](ako-bells-x-copies.md) and [build-oro-infernal-step.md](build-oro-infernal-step.md).

**Unit.** Single-target damage per second in weapon units = % attack damage per second x the granting weapon's
average listed damage / 100. Generic scaling (tree, gear, crit) is treated as equal for every engine. That flatters
Ako's a little: it is physical and its bell hits always crit, while Oro's is fire with no physical damage.

## Result

| engine | case | % attack dmg/s | weapon avg | weapon units/s |
|---|---|---|---|---|
| Infernal Step (Oro's) | all tests pass, 10 flames | 51,314% | 316 | **162,151** |
| Infernal Step (Oro's) | same, 60% uptime under mechanics | 30,788% | 316 | 97,291 |
| Infernal Step (Oro's) | replay first strike only, Shades additive | 8,998% | 316 | 28,433 |
| Infernal Step (Oro's) | same, 5-flame cap, 60% uptime | 2,785% | 316 | 8,799 |
| Ako's bells (Martial Artist) | limit: 10 events/s, full coverage, 4 Shades | 22,813% | 123 | **28,060** |
| Ako's bells (Martial Artist) | realistic: 5.25 events/s, 4 Shades same instant | 12,130% | 123 | 14,920 |
| Ako's bells (Martial Artist) | Shade hits pop bells | 3,583% | 123 | 4,407 |
| Ako's + Squire (Knight) | Squire at 0.5x player, Tempest Bells only | 4,272% | 123 | 5,255 |
| Ako's + Squire (Knight) | Squire at 1x player, 4 Shades | 6,747% | 123 | **8,298** |
| Siege of Sands (Elysium) | 9 mirages, Uhtred x1.8, 4 Shades | 14,959% | 62 | **9,200** |
| Siege of Sands (Elysium) | 1 mirage, no Uhtred | 865% | 62 | 532 |
| Tear Through Reality (Benevolence) | tear ignites (Chaos Incarnate) | 1,466% | 266 | **3,906** |
| Tear Through Reality (Benevolence) | tear does not ignite | 858% | 266 | 2,287 |

Reading:

- **Ceiling:** Infernal Step is about 6x Ako's at its limit (162k vs 28k). Even with 60% uptime under mechanics it is
  still about 3.5x.
- **Floor:** Infernal Step's floor (8.8k, when the key tests fail) is below Ako's realistic case (14.9k). Ako's needs
  only two tests to hold: bells survive Ako's hits, and the shockwave cooldown is per bell. Infernal Step needs
  afterimage replay, the flame cap, Shade product and cancel.
- **Order:** Siege of Sands and Tear Through Reality come last at both ends. Their granting weapons are weak one-hand
  swords, and neither skill is a Strike, so Echoing Strikes can't touch them.

**Recommendation:** keep Infernal Step as the main build. Ako's bells become the fallback if the replay test fails
(test 1 in docs/sim-oro-infernal-step.md). The two can't share a character, because one is a Smith of Kitava (Warrior)
build and the other is Martial Artist (Monk). So the decision is made from the Dec 4 text and the first dummy tests,
not by combining them.

## Ako's bells at the limit (what "limit" means)

Every lever at its cap:

| lever | cap | source |
|---|---|---|
| Hollow bells | 6 (3 + 2 Ako's + 1 Overabundance II) | 21 s x 0.6 = 12.6 s lasts about 6 spawns at 2.05 s each, so the 6 just fit |
| shockwaves per bell | 10/s | hidden "bell shockwave cooldown ms [100]" |
| Tempest Bells | 6 at 3.33/s | "once every 0.3 s" |
| distinct hit events | 10/s | needs about 6.7 Tempest Flurry uses/s, or Hollow Form images, or Shade copies that land at a separate instant |
| coverage | 100% | Whirling Assault 360° and +1.4 m; Shades placed round the boss |
| Shades | 4 (Golem Hunger) | about x3 on the strike only |
| Way of the Mountain | 15% more | lost while you take hits |

At the cap, shockwaves make up about 72% of the damage (14,220%/s Hollow + 2,380%/s Tempest), Shade-boosted strikes
about 14%, and Hollow Resonance about 2%. Nothing in public text lifts the 10/s or 6-bell caps, so ~28k weapon
units/s is the ceiling until the Dec 4 text.

## The three sword uniques side by side (sourced, poe2db 2026-11-30)

| | Infernal Step | Siege of Sands | Tear Through Reality |
|---|---|---|---|
| granted by | Oro's Sacrifice (2H, 248-384 fire) | Elysium (1H, 46-77) | Benevolence (1H, 40-54 + 144-295 chaos) |
| tags | Attack, Melee, **Strike**, Fire | Attack, Melee, Channelling, Staged | Attack, Melee, Fire, Chaos, Duration |
| core text | 227%, 2 + 3 Strikes per flame, 15% more per flame; Oro's +12% as extra fire per flame | 468% dash; mirages at 974% "based on the amount of sand gathered"; 9 stages; 5 s cooldown | 572% dash (+100% as fire), 4 s cooldown; tear 974% "Does not Hit, but Ignites targets as though Hitting them", 7 s |
| Echoing Strikes | yes (Strike) | **no** | **no** |
| Shades copy | yes (Ambushing melee attack) | yes (whole use, if mirages count as part of it) | dash yes; Shade tears add nothing (only the strongest ignite counts) |
| scaled quantity | flames x strikes x copies (quadratic in flames, then x18) | mirages x uses (Uhtred) | ignite magnitude (linear) |
| key unknowns | flame cap and decay, replay, cancel | mirages per stage; Uhtred on a granted skill | Chaos Incarnate text (can chaos ignite?) |

Why Infernal Step wins: it is the only one of the three where one quantity (flames) feeds three buckets (more strikes,
more damage per strike, extra fire). Two whole-use copy layers (afterimages and Shades) then multiply it. Siege of
Sands has one scaled quantity (mirages) and one copy layer (Shades). Tear Through Reality's ignite doesn't stack, so
copies add nothing to it.

## Squire with Ako's and its own bells

Owner follow-up (cmsg_01RxGYnd78N9kMbbAJ5pWDhUMJCYoj5ge8nR7LbKn9c9ae). Sourced Squire facts (see
[theorycraft-squire.md](theorycraft-squire.md)): it holds any melee weapon in its own weapon slot, it is taught skills
through a gem screen, and Summon Squire has its own support sockets.

- **Possible on paper.** A Squire holding Ako's that is taught Tempest Bell gets "+2 to Limit" for bells it creates,
  and its own Ako's hits don't count toward any bell's limit. Ako's text says "Bells take to destroy" with no owner
  clause, so the Squire's hits may also spare the player's bells, and the reverse.
- **The brake is the class.** A Knight player can't take Martial Artist, so neither actor has Hollow Focus. That leaves
  Tempest Bells only: 119% per shockwave, once per 0.3 s per bell, 5 bells per actor. That is about 2,000% attack
  damage per second per actor, against 14,200% from 6 Hollow bells. Two independent hitters easily reach the 3.33
  hits/s per bell, so the Squire adds bells, not hit rate.
- **Result:** about 5,300 weapon units/s with the Squire at half the player's damage, and about 8,300 at full damage
  with 4 Shades. That is below Martial Artist Ako's (15k-28k) and level with Siege of Sands.
- **Where a Squire with Ako's helps:** if allied hits are allowed to trigger a bell, a Squire with Ako's can sit at the
  player's Tempest Bells and keep them up without the player holding Ako's. The player's bells still need a quarterstaff
  to place, though, so the player can't hold Oro's at the same time.
- **Tests (1.0):** can a Squire be taught Tempest Bell, and does it build Combo; do Squire hits trigger the player's
  bells; does Ako's on the Squire count as "Bells you create" for the Squire's bells; Squire damage relative to the
  player.

## Untested cross-lead (not modelled)

Hollow Form (Martial Artist) makes images that each "perform a Socketed Melee Attack once". If an item-granted skill
such as Infernal Step can be socketed into it, and an image performs the whole multi-strike use, then images would
multiply Infernal Step uses, and that would beat both builds. Three things make this unlikely: item-granted skills
usually can't be socketed into Meta gems; Oro's must be wielded (2H sword) while Martial Artist rules out Smith; and the
images may not carry Sacrificial Flames. 1.0 test: try to socket Infernal Step into Hollow Form.
