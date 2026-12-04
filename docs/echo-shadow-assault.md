# Echoing Strikes on Shadow Assault: the trigger route under additive cloning

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhU4RvDv1NQR83rkF9sKiKwBG): "Explore 3 deeply", where idea 3 is Shadow Assault as
the empowered Strike. Each afterimage's Final Strike could send every Shade to dash, which is a trigger, not a copy, so
it could stay multiplicative even if copies are additive. Numbers: `python -m pos_pipeline.sim_shadow_assault`. This is
tooltip arithmetic and untested.

## Sourced text (poe2db, fetched 2026-12-03)

- **Shadow Assault** (dagger, L13 78%, 110% attack speed): "Strike rapidly three times, with the Final Strike creating a
  Shade that dashes through enemies, and causing any other Shades you have to teleport to the target and repeat the
  dash. When Ambushing, dash to target and immediately perform the Final Strike." **Shade Dash** 177%, 90% attack speed.
- **Shades:** "The damage penalty only applies to Skills you are also performing", so dashes are at full damage.
  "Default duration of 6 seconds ... affected by modifiers to Skill Effect Duration." Default limit 3.
- **Echoing Strikes:** requires a sword; Empower 10 s; "afterimages that use that same Strike in additional locations".
- **Golem Hunger:** 31-96 physical, 123% increased physical (about 142 average), +1 Shade Limit while held.

Assumed: L20 = 1.4x L13; rare 2H sword = 286.5 average (repo convention); 0.5 s per weapon swap; additive copies;
Deadeye max plan (14 afterimages); Shades 6 on the dagger set and 5 on the sword set.

## Result

**One empowered use inside Eclipse (weapon units = % x weapon average / 100)**

| case | weapon units |
|---|---|
| Worldcutter, rare 2H sword | 134,661 |
| Shadow Assault, afterimages order dashes, full damage | 63,235 |
| Shadow Assault, afterimage-ordered dashes 50% less | 35,234 |
| Shadow Assault, afterimages don't order dashes | 7,232 |

**120 s boss fight: Worldcutter inside Eclipse, Shadow Assault outside**

| world | Echoing on | uptime | weapon units/s |
|---|---|---|---|
| default | Worldcutter | 84% | 33,739 |
|  | Shadow Assault in the gap | 97% | 31,380 |
|  | not used | 84% | 25,788 |
| afterimage dashes 50% less | Worldcutter | 84% | 33,739 |
|  | Shadow Assault in the gap | 97% | 30,397 |
|  | not used | 84% | 25,788 |
| afterimages don't order dashes | Worldcutter | 84% | 33,739 |
|  | Shadow Assault in the gap | 92% | 28,351 |
|  | not used | 84% | 25,788 |
| 0.5 Glory per Darkness | Worldcutter | 74% | 30,496 |
|  | Shadow Assault in the gap | 97% | 31,448 |
|  | not used | 74% | 23,340 |
| Smith-level Frenzy (10 afterimages) | Worldcutter | 84% | 31,870 |
|  | Shadow Assault in the gap | 97% | 30,835 |
|  | not used | 84% | 25,788 |
| Infiltrator (8 afterimages, 9.8 s cooldown) | Worldcutter | 84% | 32,021 |
|  | Shadow Assault in the gap | 97% | 30,574 |
|  | whichever comes first | 84% | 32,061 |
|  | not used | 84% | 25,788 |

## Reading

- **As damage, the trigger route loses by about 2x.** Even if every afterimage sends every Shade to dash at full damage
  (90 dashes per use), an empowered Shadow Assault is worth 63k weapon units against 135k for an empowered Worldcutter.
  The dagger's base is half the sword's, and a dash is 248% against Worldcutter's 2,060%. Each extra Shade adds about
  10k to Shadow Assault and 8k to Worldcutter, so parity would need about 45 Shades.
- **As a Glory battery, it roughly ties.** Fired in the gap between Eclipses, 90 dashes at 70% crit give about 300
  Darkness through Grim Bargain. That's three Eclipses' worth of Glory, so Eclipse comes straight back. Uptime goes from
  84% to 97%. Total damage is 31.4k against 33.7k for Echoing on Worldcutter (−7%), and it wins (+3%) if Glory per
  Darkness is 0.5. It makes uptime almost independent of the unpublished Glory rate.
- **Holds without the trigger:** even if afterimages don't send the dashes, the battery gives 92% uptime (28.4k).
- **Unconditional finding: Shadow Assault is the best gap filler.** Shade dashes don't need an Ambush and take no
  penalty, so 6 Shades dash on every Final Strike outside Eclipse. Glory refills in about 2.3 s (Cyclone took 3.7 s),
  and the Shades are topped up at the same time.
- **Breaks if** Darkness gained at a full pool doesn't count for Glory. Then the battery adds at most 30 Glory per gap.
- **Infiltrator** (two stored uses, faster cooldown) gains nothing from splitting Echoing between the two targets.
- **Owner's exclusion rule:** "copies re-triggering their own skill effects" was judged intended and likely guarded
  (2026-12-03). Afterimage-ordered dashes are in that family, which is why the "don't order dashes" row matters.

**Recommendation:** keep Echoing on Worldcutter as the default. Use Shadow Assault as the gap filler in every case.
Switch Echoing to Shadow Assault in the gap only if 1.0 shows Glory per Darkness at about 0.6 or below, or measured
Eclipse uptime under about 75%.

## 1.0 tests

1. Echoing on the sword, swap to the dagger within 10 s: is Shadow Assault empowered?
2. Count Shade dashes from one empowered Shadow Assault with 1 Shade and 0 Frenzy: 1 means afterimages don't send them,
   3 means they do.
3. Do afterimage-ordered dashes take the "50% less damage with Afterimages"?
4. Glory per Darkness, and whether Darkness gained at a full pool counts.
5. Do Shade dash crits trigger Grim Bargain?
