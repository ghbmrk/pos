# Echo Flicker Knight: full build (theory, pre-1.0)

Owner ask 2026-12-05: flesh out the Echoing Strikes x Flicker Strike Knight in full, with tree
priorities, gear priorities and supports. Pure theory: no in-game checks exist before 1.0, so each
open rule takes the most likely reading, stated as an assumption.

## Owner rulings this build rests on

| Rule | Reading used |
|---|---|
| Echoing afterimages | perfect copy of the whole empowered use (skill text) |
| Lochtonial Caress | copies each charge **gain** to allies in Presence; losses are not synced |
| Burst | must come out of the gate, no setup phase |
| Bar | meta-level defence AND offence, not burst alone |
| Crit | crit **chance** removed from the 1.0 passive tree; crit damage nodes remain |

Further assumption: the Empower from Echoing (cast with a sword) survives the swap to the quarterstaff
set. Without it the build does not exist.

## Sourced text (poe2db)

- **Echoing Strikes**: Spell, 12.8 s cooldown, needs a sword; consumes all Frenzy; Empowers the next
  Strike for 10 s; 2 + 1 afterimage per Frenzy consumed; afterimages deal 50% less damage.
- **Flicker Strike** (L20): quarterstaff Strike, 327%, attack speed 50% of base; "Teleports and Strikes
  2 additional times per Power Charge, with 285% more Attack Speed"; cannot gain Power Charges while
  using; quality: up to 20% more crit chance and 20% chance to not remove charges. Tags include
  ConsumesCharges, SkillConsumesPowerChargesOnUse.
- **Redflare Conduit** (body armour, Anchorite Garb): 20% chance to gain a Power Charge on Hit; lose all
  Power Charges on reaching maximum; Shocks you at maximum.
- **Lochtonial Caress** (gloves, Tempered Mitts): share charges with allies in your Presence.
- **Serpent's Egg** (amulet, Gold Amulet): gain an additional Charge when you gain a Charge.
- **Powertread** (boots, Hunting Shoes): +1 maximum Power Charges; 12% increased Critical Damage Bonus
  per Power Charge; 15-20% movement speed; evasion/ES.
- **Summon Squire**: can only use Melee Attacks, Warcries and Marks; has its own equipment (no
  jewellery).
- **Rakiata's Flow** (lineage support, can support Flicker): Hits treat enemy elemental resistances as
  inverted.

## Shape of the build

- **Player** = Frenzy + damage. Blood Rage turns banked Rage into ~8 Frenzy instantly, which Echoing
  needs first. The player wears Serpent's Egg, so every gain (own or shared) is doubled.
- **Squire** = Power pump. Redflare + Caress + Cyclone: Cyclone hits many times a second, each hit has
  a 20% chance to give the Squire a Power Charge, and Caress copies each gain to the player. The
  Squire dumping at max costs the player nothing.
- **Damage** = one echoed Flicker per Echoing cooldown carries most of the damage.

### Charge budget

| Pool | Max | Source of max |
|---|---|---|
| Frenzy | 8 | base 3, Fervour +2, +3 from other tree nodes or jewels |
| Power | 7 (+1 counted) | base 3, Powertread +1, Overflowing Power +2, one more (Lust for Power / Power Within); One with the Storm counts +1 for quarterstaff skills |
| Rage | ~57 | base + Anger Management +15, Battle Trance +8, Unforgiving +4 |

### Per-use numbers (expected values)

- Flicker strikes per use: 1 + 2 x P. With P = 7 + 1 counted and Heightened Charges (20% chance to
  double the consumption benefit): 1 + 2 x (7 x 1.2 + 1) ~ **19.8 strikes**.
- Echo factor: 1 + 0.5 x (2 + F). F = 8 with Heightened Charges on Echoing (x1.2): ~**6.8**.
- Echoed use: 19.8 x 6.8 ~ **135 strike-equivalents** ~ 44,000% of weapon damage (at 327%), x1.15 Leaf
  the Crusade vs rare/unique ~ **51,000%** over ~6 s, before support and res multipliers.
- Rakiata's Flow on an elemental-damage Flicker: a boss at +30% elemental res is treated as -30%,
  ~x1.86 on that portion. Lightning damage also Shocks, which feeds the Siphoning upgrade below.

### Power income and cycle

- Squire Cyclone at ~330% of base attack speed, 20% per hit: ~1-1.5 Power/s on a single boss.
  Serpent's Egg on the player doubles each shared gain: ~2-3 Power/s, so 0 to 7 in ~2.5-3.5 s.
  Packs fill faster (many targets).
- Flicker blocks the player's gains during its own use, so Squire income only counts between uses.
- Cycle on a boss: refill ~3 s, echoed Flicker ~6 s; Echoing at 12.8 s base, ~9.5 s with ~25-35%
  faster cooldown recovery, which matches the refill + use time. One echoed use per cycle.
- **Sustained ~5,000-5,500% of weapon damage per second** before Rakiata/elemental multipliers
  (~9,000-10,000% with them). Burst ~51,000% (~80,000% with Rakiata) over the first echoed use.

## Opener (no run-up)

1. Arrive with Rage banked (Eternal Rage regenerates it out of combat) and any Power left from the
   last pack.
2. Blood Rage: ~8 Frenzy (doubled gains with Serpent's Egg make the cap easy).
3. Squire starts Cyclone on the boss: Power flows in at ~2-3/s.
4. Cast Echoing on the sword set as soon as Power reaches ~4-5 (the 10 s Empower window covers the
   rest of the refill).
5. Swap to quarterstaff and Flicker at 7 Power: echoed use lands ~3-4 s after engage, ~1 s if Power
   was carried in.

Order to keep: Frenzy first (Echoing needs it), Power last (Flicker needs it). Never Flicker before
Echoing in an opener: Flicker eats the Power.

## Squire positioning (owner point 2026-12-05)

Caress only shares with allies **in the Squire's Presence**, and Cyclone only pays when it hits. So the
Squire has to keep up with a player who teleports.

- **Bosses**: not a problem. Flicker teleports from enemy to enemy, and on a lone boss every strike
  lands on the boss, so the player stays at the boss and the Squire Cyclones there too.
- **Adds and split bosses**: strikes can jump to adds, and Presence covers an area, so the player
  stays in range while fighting in one arena.
- **Maps**: the real gap. Flicker jumps through a pack faster than the Squire walks. Fixes, in order:
  1. Movement speed on Squire boots and Cyclone's own movement while channelling.
  2. Presence area of effect on the player or Squire, if 1.0 has it, to widen the share radius.
  3. Companions are usually pulled back to the player when too far (assumed for the Squire, as for
     other companions).
  4. Accept it: mapping runs on Power carried between packs; the Squire refills while the player
     clears the next screen.
- Squire defence matters more than its damage: it must stay alive on the boss to keep sharing.

## Ascendancy (Knight)

Order: Esteemed Mentor (Squire) > Leaf the Crusade (15% more vs rare/unique, plus its defence) >
Righteous Bastion (Guard, 25% damage blocked for 4 s) > Bannerlord or Glorious Entrance.

## Tree priorities

1. **Max Frenzy to 8**: Fervour (+2) and the nearest other +max Frenzy nodes. Each Frenzy adds
   +0.5 to the echo factor (x1.07-1.08 per point at F=8).
2. **Max Power to 7 and One with the Storm**: Overflowing Power (+2), Lust for Power / Power Within
   (+1), One with the Storm (+1 counted on quarterstaff skills). Each Power adds 2 strikes to every
   copy (~x1.12 per point at P=8).
3. **Max Rage**: Anger Management (+15), Battle Trance (+8), Unforgiving (+4). More Rage = more
   Frenzy from Blood Rage.
4. **Defence to meta level**: life, armour or evasion clusters near the Duelist start, resistance caps,
   block. Quarterstaff means no shield, so Guard and armour carry the mitigation.
5. **Crit damage nodes** (chance is gone from the tree): crit chance comes from the quarterstaff base,
   Flicker quality (20% more) and Powertread's crit damage per Power.
6. **Quarterstaff / Strike damage and attack speed** last: they multiply only one bucket.

Avoid: Resonance (turns Blood Rage Frenzy into Power, starving Echoing), anything that eats Power
(Lich Price of Power style effects).

## Gear priorities

### Player

1. **Serpent's Egg** (amulet): doubles every Frenzy and shared Power gain. Highest priority.
2. **Quarterstaff**: high physical or lightning damage, crit chance, attack speed. Lightning flat
   damage enables Shock (Siphoning upgrade) and Rakiata's Flow value.
3. **Powertread** (boots): +1 max Power, crit damage per Power, movement speed, evasion/ES.
4. **Sword for set 1**: only needed to cast Echoing. Cheap; Spirit or defence stats if bound skills
   allow.
5. Body, helm, rings: life, resistances, armour/evasion, Spirit for Eternal Rage (100).

### Squire

1. **Redflare Conduit** (body): the Power pump. The Vaal-cultivated version adds +1 Power/s with no
   hits, which also fixes pre-fight Power.
2. **Lochtonial Caress** (gloves): shares each gain to the player.
3. **Two-handed sword or dual swords** for Cyclone: attack speed first (more hits = more Power), then
   accuracy.
4. **Boots**: movement speed (positioning), then life/res.
5. Helm/other: life, resistances, armour: the Squire must survive to keep sharing.

## Supports

### Flicker Strike (player)

| Support | Why |
|---|---|
| Heightened Charges | 20% chance each consumed Power counts double (~x1.17 strikes) |
| Perpetual Charge | chance to keep charges; more Power left for the next use |
| Rakiata's Flow (lineage) | inverted enemy elemental res, if the damage is elemental |
| Close Combat II | more damage up close; Flicker always teleports adjacent |
| Supercritical or Brutality III | pick by damage type: crit-heavy vs pure physical |
| Rapid Attacks I/II | only if Power is plentiful (faster strikes, same Power cost) |

### Echoing Strikes (player)

- Heightened Charges: each consumed Frenzy counts double 20% of the time (~x1.13 echo factor at F=8).
- Perpetual Charge: keeps some Frenzy for the next cycle.
- Olroth's Conviction (Empower 2 more uses) is **not** worth it here: every echoed use needs a full
  Power refill, so Power, not Empower, binds.

### Blood Rage (player)

- Charge Profusion I/II: extra Frenzy per gain (II also adds random charges, which can be Power).

### Cyclone (Squire)

- Charge Profusion I/II: extra Power per Redflare gain; each extra gain is copied to the player.
- Attack-speed supports: more hits = more 20% rolls.
- No damage supports needed: the Squire is a pump and a body.

## Mapping

Flicker clears packs by itself (teleports to nearby enemies). Squire Cyclone in packs hits many targets,
so Power income is several times the boss rate. Echoing is a boss tool; on maps use plain Flicker and
save Echoing for rares.

## Upgrade: lightning Flicker + Squire Siphoning Strike

If the player's Flicker carries enough lightning to Shock the boss, swap the Squire from Cyclone to
Siphoning Strike (quarterstaff). Each Siphoning hit on a Shocked enemy consumes the Shock for a Power
Charge plus bonus chances (~3.4 Power per hit with Egg), and every player strike re-Shocks. That should
roughly triple Power income and shorten the refill to ~1 s. It costs Cyclone's mapping hits and needs
lightning damage on the player.

## Correction to the earlier Worldcutter comparison

The reply on 2026-12-05 put this build at ~30,000%/s sustained against Worldcutter Deadeye's ~16,000%/s.
That Flicker figure was not in the same units. Recomputed here with all of this build's own multipliers:
~5,000-5,500%/s base, ~9,000-10,000%/s with Rakiata's Flow on elemental damage. The Worldcutter figure
(~16,000%/s with Shades and Eclipse, ~11,000%/s if Shades only add) also depends on crit-driven Glory,
which the 1.0 crit-chance removal cuts, so ~11,000-13,000%/s is more realistic.

Revised verdict: **sustained damage is roughly a tie**, Worldcutter has the bigger single hit after
setup, and this build has the better defence (Knight Guard, Leaf the Crusade, a Squire body) and a
setup-free opener. Recommendation stands for the Knight build on defence and opener, not on raw damage.

## Against Oro's Infernal Step (owner ask 2026-12-05)

Figures from the earlier Oro's sims (same %-of-weapon units, rough):

| | Oro's Infernal Step (Deadeye/Smith, Echoing) | Echo Flicker Knight |
|---|---|---|
| Sustained boss | ~20,000-100,000%/s (low end if the echo does not replay the whole use or flames decay; ~32,000 without Shades) | ~5,000-10,000%/s |
| Opener | needs flames ramped (~5-8 s) unless carried in | ~3-4 s, ~1 s with Power carried |
| Defence | Smith baseline; Deadeye weaker; 10-15 s uses lock movement | Knight Guard, Leaf the Crusade, Squire body |
| Cost | Oro's Fingers (likely very expensive at 1.0, maybe out of reach) + Giant's Blood setup | cheap uniques (Caress ~0.1 div, Redflare base likely cheap, Egg, Powertread) |
| Risk | whole-use replay, cancelable uses, flame carry | Empower surviving the weapon swap |

Verdict: when Oro's is affordable, Infernal Step out-damages this build by roughly 3-10x. It is a
different build, not a gear upgrade: sword-based, with Echoing on Infernal Step. Echo Flicker Knight is
the affordable plan with the better opener and defence. Start here; move to Oro's only if the price
allows.
