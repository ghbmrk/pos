# Strikes compared: the initial Oro's build, and the Ako's bell build

## Part 1: every Strike for the initial build (Oro's Sacrifice, Smith of Kitava)

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUSkTAdTqLyfA7UrPpaR2LYi): "all strikes for initial build". The build holds a 2H
sword (Oro's) with a dagger second set for Shades, and runs Echoing Strikes (8 Frenzy, 10 afterimages), 4 Shades
under Eclipse, and 10 Sacrificial Flames. Oro's "12% of Damage as Extra Fire per flame" carries no "with this weapon",
so it lifts every Strike while the flames last. Numbers: `python -m pos_pipeline.sim_strikes`, in % attack damage per
second with Oro's as the weapon for all, so the column is directly comparable.

Which Strikes qualify: with a 2H sword in hand, only sword Strikes work. Mace, spear, quarterstaff and talisman Strikes
need a weapon the two sets don't hold. Dagger Strikes (Shadow Assault and others) run on the Golem Hunger set at about
0.45x the damage and are there to set up Shades.

| Strike | % per use | use time s | %/s with layers | note |
|---|---|---|---|---|
| **Infernal Step** (all tests pass) | 32 strikes | ~14 | **51,314%** | the whole use is echoed and copied |
| Infernal Step (replay first strike only, Shades additive) | 32 strikes | ~14 | 8,998% | |
| **Worldcutter** | 2,060% | 1.78 | **12,949%** | 3 stages, sum rule |
| Perforate | 840% | 1.36 | 6,247% | 3 stabs + drill (drill hit count guessed); bleed lost |
| Cyclone | 78% | 0.13 | 4,049% | channel; Echoing covers a fraction of a second |
| Charged Slash | 187% | 0.38 | 3,694% | Ready Stance: chaining projectiles |
| Bloodied Blade | 374% | 0.94 | 3,586% | gore explosion needs a Parry; bleed lost |
| Engage | 202% | 0.44 | 3,546% | explosion and Frenzy only on a Parried target |
| Haemorrhage | 309% | 1.06 | 2,721% | Rupture and gore need Bleeding |
| Sand Scour | 218% | 0.69 | 2,643% | Sand Disks spend a Frenzy Charge that Echoing wants |

Reading:

- **Infernal Step stays first by 4x or more.** It is the only Strike where one use lasts long enough (~14 s) for a
  single Echoing cast (12.8 s cooldown) to cover the whole use, and where the scaled quantity (flames) raises the hit
  count, the damage per hit and the extra fire together. Even in the failure case (8,998%) it still beats every fast
  Strike and falls below only Worldcutter.
- **Worldcutter is second (12,949%), the burst slot.** All of its damage is in one hit, so the one echoed use every
  12.8 s carries a large share of it. Use it between Infernal Step uses and at phase changes (docs/worldcutter-one-shot.md).
- **The fast Strikes all land at 2.6k-6.2k.** For them Echoing is almost nothing, because one empowered use every
  12.8 s is a tiny share, so they only get Shades and flames. Perforate leads them only if its drill hits about 3 times
  (unpublished).
- **Oro's has "No Physical Damage", so bleed payoffs are dead on this weapon:** Haemorrhage's Rupture and gore, the
  Perforate drill's bleed, and Bloodied Blade's gore. They would come back on a physical sword, but then Infernal Step
  and the flames are lost.
- **Recommendation:** Infernal Step as the main skill, Worldcutter for burst, Cyclone for mapping (unchanged).
  If the replay test fails, Worldcutter + Perforate is the next pairing; check Perforate's drill hit count at 1.0.

## Part 1b: Strikes unlocked by dropping Shades (no dagger set, Eclipse kept)

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUYDyPNZhEoSQg6JCdsUHier): "all the strike skills then unlock to be tested".
Without Shades, weapon set 2 can hold any weapon, so every mace, spear, quarterstaff and talisman Strike becomes usable.
Echoing is still cast from the Oro's set; its empower has to survive the automatic swap (test 1 below).
Numbers: `python -m pos_pipeline.sim_strikes`.

Unit: base-weapon units per second = % per use x uses per second x the best non-rune base of that weapon type (PoB
`Data/Bases`) x 3 for a good rare's local mods x Eclipse x1.9 (30 Darkness), plus one echoed use (10 afterimages) per
12.8 s. Skill % values are PoB L20 `baseMultiplier`. Second hits and payoffs come from poe2db text, and how often
they land is guessed (see notes). Oro's skills are shown in the same unit as a reference: Oro's 316 average already
includes its local mods, and 10 flames.

| Strike | weapon (base) | % per use | units/s | note |
|---|---|---|---|---|
| Infernal Step (Oro's, all tests pass) | 2H sword (Oro's) | 32 strikes | 102,696 | reference |
| Worldcutter (Oro's, 10 flames, no Sand Stance) | 2H sword (Oro's) | 2,060% | 25,916 | reference |
| Infernal Step (Oro's, replay first strike only) | 2H sword (Oro's) | 32 strikes | 19,790 | reference |
| Perfect Strike | 2H mace (Ironwood Greathammer) | 1,132% | 8,163 | Perfect Timing 1,132% (normal 343%); channel |
| Boneshatter | 2H mace | 674% | 7,462 | shockwave 724% vs primed or heavy stunned enemies, half of uses |
| Siphoning Strike | quarterstaff | 421% | 7,354 | 624% shockwave on Shocked targets, 30% of uses |
| Blood Hunt | spear | 730% | 7,254 | 487% payoff needs Bleeding (a physical spear can bleed) |
| Lunar Assault | talisman | 375% | 5,940 | Werewolf; does the empower carry into shapeshift? |
| Whirling Assault | quarterstaff | 652% | 5,806 | 4 spins guessed |
| Ice Strike | quarterstaff | 260% | 4,727 | 3-use cycle |
| Fangs of Frost | spear | 520% | 4,518 | second hit half of uses |
| Tempest Flurry | quarterstaff | 188% | 4,389 | Final Strike 200% guessed |
| Primal Strikes | spear | 468% | 3,862 | payoff half of uses |
| Killing Palm | quarterstaff | 281% | 3,861 | |
| Rapid Assault | spear | 702% | 3,447 | 5 flurry hits guessed |
| Flicker Strike | quarterstaff | 327% | 3,277 | no Power Charges assumed |
| Armour Breaker | 2H mace | 181% | 2,470 | |
| Whirling Slash | spear | 218% | 1,618 | |

Reading:

- **None of the unlocked Strikes reaches the Oro's skills.** The best one, Perfect Strike, is about a third of
  Worldcutter and about 40% of Infernal Step even in Infernal Step's failure case. Two reasons: a set-2 weapon doesn't
  get Oro's per-flame extra fire (x2.2 at 10 flames, item stats only apply while held), and fast Strikes get almost
  nothing from Echoing.
- **Big single hits rank highest among them** (Perfect Strike, Boneshatter's shockwave, Blood Hunt's payoff), because
  one echoed use every 12.8 s is a larger share of their damage. That is the same pattern as Worldcutter.
- **Weapon set 2 is worth a skill only for utility, not damage:** Boneshatter or Staggering Palm (Quarterstaff) for
  heavy-stun lock, or Perfect Strike as a second burst if Worldcutter's afterimages fail to copy stages.
- **Recommendation:** keep the plan (Infernal Step, Worldcutter, Sand Stance). Test only Perfect Strike and
  Boneshatter from this list, and only if the swap test passes.

Tests at 1.0, in order:
1. Echoing cast on the sword set, swap to a mace: does the empower survive the swap and apply to a mace Strike?
2. Perfect Strike: do afterimages copy the Perfect Timing hit (1,132%) or the normal one (343%)?
3. Under Eclipse, does a channelled Strike (Perfect Strike, Worldcutter) count as an Ambush on release?
4. Boneshatter: does the 724% shockwave fire on a boss that is Primed for Stun, and how often?

## Part 2: quarterstaff Strikes for the Ako's bell build

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUBjmTKhHvygzTdowEJDAxWA): "Compare best strikes for build". Read as the Strike
that drives the Martial Artist + Ako's Answer bell turret ([ako-bells-x-copies.md](ako-bells-x-copies.md)). Numbers:
`python -m pos_pipeline.sim_strikes`. The text is from poe2db (fetched 2026-11-30); the guesses are marked in the
code.

**What a Strike is for here.** Shockwaves make up ~75-90% of this build's damage. A Strike is scored on hit events per
bell per second (the cap is 10 for Hollow bells and 3.33 for Tempest Bells) times the share of bells its area reaches.
Its own damage comes second. Assumptions: 6 Hollow bells and 6 Tempest Bells, Ako's 1.3 attacks per second, 50%
increased attack speed.

| Strike | hits per bell per s | Hollow | Tempest | own | total %/s | note |
|---|---|---|---|---|---|---|
| Whirling Assault | 2.5 | 3,548% | 1,781% | 407% | 5,736% | 360°, +1.4 m range, 20% more area; spin count guessed (4) |
| Tempest Flurry | 3.6 | 3,079% | 1,428% | 451% | 4,958% | third use Strikes 3 times; +0.4 m range |
| Ice Strike | 2.0 | 1,893% | 950% | 532% | 3,374% | final strike +0.7 m |
| Staggering Palm | 1.0 | 1,488% | 747% | 349% | 2,583% | chains through every bell |

## Reading

- **Tempest Flurry is the safe pick.** Its numbers are all published, and it makes the most hits per bell
  (3.6/s). Its weakness is reach: a small strike area covers about 60% of the bells.
- **Whirling Assault wins only if a use spins 4 or more times.** The spin count is not published. Total by spin count:
  2 → 2,868%, 3 → 4,302%, 3.5 → 5,019% (about even with Flurry), 4 → 5,736%, 6 → 8,311%. Its advantage is reach: it hits
  in a 360° circle with +1.4 m range, so it reaches every bell within 3 m of you.
- **Ice Strike** deals the most damage of its own, but it makes the fewest hits, and hits are what this build needs.
- **Staggering Palm is the off-plan interaction, but it ranks last.** Bells are "always Primed for Stun", so hitting a
  bell first sets off "additional dashing Strikes to other Primed targets". That gives one dash per bell, so it reaches
  every bell, and it heavy stuns the boss whenever the boss is primed. The dashes take time, though, so each bell is hit
  only about once per second. Its buff (Quarterstaff Attacks also fire piercing projectiles, renewed by every bell it
  heavy stuns) can stay up permanently. Use it as a support skill for stun lock and extra projectile hits, not as the
  main Strike.
- **None of them reaches 10 hits per bell per second**, so attack speed is the stat that matters most for every one.
  Hollow Form images (Martial Artist) are the only other source of separately timed hits.
- **Ruled out:** Siphoning Strike (Ako's makes bells immune to Shock, so there is nothing to consume). Killing Palm and
  Crushing Fear: they Cull bells, which destroys the turret. Crushing Fear's 1,449% shockwave on kill is limited by
  bell spawns, about 0.5 per second. Flicker Strike needs a Power Charge income. Shades copy every Strike the same way,
  so they don't change the ranking.

## Recommendation

Make Tempest Flurry the main Strike. At 1.0, test Whirling Assault's spin count: if it is 4 or more, Whirling Assault
becomes the main Strike. Keep Staggering Palm as a second skill for the projectile buff and stun lock.

## 1.0 tests

1. Whirling Assault hits per use (count shockwaves from one bell).
2. Tempest Flurry Final Strike damage, and whether the 3-strike use hits a bell 3 times.
3. Staggering Palm: does a stunned bell count as "first target was Stunned"? How long does each dash take? Do bells
   extend the buff?
