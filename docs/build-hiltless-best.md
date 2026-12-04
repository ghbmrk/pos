# Best Hiltless build from first principles: Energy Shield pays the bill

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhU2tmwycafwUj4bx2Udy9u1B): "There a better hiltless build you can think of? ...
Nothing else required just max using the hiltless mechanic. First principles." Owner assumptions: a support lets any
skill consume Blood-Soaked (cmsg_01RxGYnd78N9kMbbAJ5pWDhU3Scvgdg5rbxrUCJKey7ZZE); Blood Loss on the player works like
bleeding, 5 s (cmsg_01RxGYnd78N9kMbbAJ5pWDhU43dxo4abHmsZHC48VcitpU); additive cloning (1 + 0.5 x afterimages + 0.5 x
Shades). Blind pass: earlier verdicts were compared only after ranking. Numbers: `python -m pos_pipeline.sim_hiltless_pool`
(time-step sim, one target, 30 s). Tooltip arithmetic on untested 1.0 content.

## New sourced text (poe2db, fetched 2026-12-04)

- **Leech** keyword: "Leech recovers an amount of Life, Mana, Energy Shield, or Rage over one second ... Only one
  instance of Leech for each resource can provide recovery at a time." PoB-PoE2 dev still models many 2%/s instances
  under a 20%/s cap (CalcOffence `getLeechInstances`, `LeechRateBase = 0.02`). The two disagree; the game text is newer.
- **Vaal Pact**: "Leech Life 67% less quickly", "Cannot Recover Life other than from Leech".
- **Energy Shield Recharge**: 12.5% per second after a 4 s delay; "Further loss of Energy Shield resets this delay".
- **Life Recharge** (Eternal Youth, Tetzlapokal's Desire): same rule for life; ES recharge rate and start modifiers apply.
- **Prayers for Rain** (Keth Raiment body): "30% slower start of Energy Shield Recharge", "Energy Shield Recharge is not
  interrupted by Damage if Recharge began Recently" (Recently = past 4 s).
- **Essentia Sanguis** (Furtive Wraps gloves): "Life Leech is Converted to Energy Shield Leech".
- **Recoup**: "When you take damage from a Hit ...". Blood Mage **Grasping Wounds**: "Life Loss from Hits". The Hiltless
  self-damage is not a Hit, so neither applies.
- **Mind Over Matter**: "All Damage is taken from Mana before Life", "50% less Mana Recovery Rate".
- Blood Mage: **Gore Spike** "1% increased Critical Damage Bonus per 50 current Life"; **Crimson Power** "Gain additional
  maximum Life equal to 100% of the Item Energy Shield on Equipped Body Armour".

## First principles: what scales

Each paid use costs 8% of life per Hiltless (c copies) and that payment *is* Blood Loss B. With a 5 s lifetime,
B = 5 s x pay rate. Every consumer hit gains 0.6 x c x B. So

    DPS ~ 0.6 c B x uses/s x hits per use x skill %  =  3 x pay rate x c x uses/s x hits per use x skill %

Two ceilings bind the pay rate: attack speed (pay = 0.08 x life x c x uses/s) and recovery R (pay <= R on average).
- **Speed-bound** (slow host): DPS ~ life x c^2 x uses^2. Speed counts squared until recovery binds.
- **Recovery-bound** (fast host): uses/s = R / (0.08 life c), so DPS ~ R^2 / life x hits per use.
- Uses per second are scarce, so the host must deal the most damage **per use**, not per second.

Buckets on the one scalar (added damage per hit): recovery throughput, lifetime (5 s, or the whole fight if refreshed),
copies (x2), uses/s (squared while recovery allows), hits per use (Shades, afterimages), skill % per use. All multiply.

The brake the devs placed: the 8% is life, and life recovery is capped (leech one instance at a time; Vaal Pact slows it
3x; recoup needs a Hit). **The break:** the bill is "Physical Damage equal to 8% of your maximum Life", and Energy
Shield takes damage before life. The cost is priced in life but paid from a second pool with its own recovery
(recharge, uncapped % rate). Life stays full; B still counts the damage taken.

## Family coverage (at most 2 finalists each)

| Family | Finalists | Rejected (why) |
|---|---|---|
| Recovery pool (the scalar) | **ES pays (hybrid, Prayers for Rain)**; drop Vaal Pact, plain leech + regen | Vaal Pact (keyword: 3 s per instance, x0.24); Eternal Youth (each payment interrupts life recharge); Mind Over Matter (50% less mana recovery, small pool); recoup, Grasping Wounds (Hits only); Essentia Sanguis (ties; costs the life leech stream) |
| Copies | **Two Hiltless (Giant's Blood)** | one Hiltless (x0.70 of BEST) |
| Host skill | **Worldcutter-class, highest % per use** | fast Strike (x0.49: spends uses on low % hits) |
| Speed | **+100-200% on the host** (squared while recovery holds) | speed without a second pool (life floors at 30%) |
| Free hits | **Shades (h = 3.5)**; triggered consumer spells (gated) | Echoing Strikes alone (x1.5 over A = 0, kept as filler) |
| Ascendancy | **Blood Mage** (Gore Spike: life stays full, so +130% crit bonus at 6.5k; Crimson Power); Deadeye (Frenzy for Echo) | Smith, Mind Over Matter style conversions (cut Blood Loss) |
| Uniques | **2x Hiltless, Prayers for Rain** | Atziri's Acuity (Vaal Pact brake), Tetzlapokal's Desire (life recharge interrupted) |

## Result (30 s single target; ES 8k and +200% recharge rate are guesses)

| family | case | uses/s | paid/s | avg Blood Loss | min life | vs PR 93 shape (5 s window) | vs PR 93 shape (refreshed total) |
|---|---|---|---|---|---|---|---|
| reference | PR 93 shape: 2x Hiltless Worldcutter, Vaal Pact, PoB leech model, A=12, 6.5k | 0.57 | 589 | 2,643 | 84% | x1.00 | x1.00 |
| recovery | PR 93 shape under the poe2db leech keyword (one instance, 3 s under Vaal Pact) | 0.20 | 208 | 1,042 | 34% | x0.24 | x0.09 |
| recovery | drop Vaal Pact: plain leech (keyword) + 3%/s regen | 0.57 | 589 | 2,643 | 76% | x1.00 | x1.00 |
| recovery | Energy Shield 8k pays the bill (Prayers for Rain recharge), life leech on life | 0.57 | 589 | 2,643 | 100% | x1.00 | x1.00 |
| recovery | ES pays, Essentia Sanguis (life leech becomes ES leech) | 0.57 | 589 | 2,643 | 100% | x1.00 | x1.00 |
| recovery | Eternal Youth life recharge (interrupted by every payment) | 0.57 | 589 | 2,643 | 76% | x1.00 | x1.00 |
| speed | drop Vaal Pact + regen, Worldcutter +100% attack speed | 0.73 | 763 | 3,630 | 30% | x1.63 | x1.55 |
| speed | ES pays, Worldcutter +100% attack speed (BEST) | 1.03 | 1,075 | 4,875 | 95% | x2.59 | x2.46 |
| speed | ES pays, Worldcutter +200% attack speed | 1.43 | 1,491 | 6,811 | 86% | x4.26 | x4.23 |
| pool | BEST with ES 5k, life 5k (more realistic hybrid) | 1.00 | 800 | 3,723 | 88% | x1.90 | x1.82 |
| copies | BEST with one Hiltless | 1.03 | 537 | 2,511 | 100% | x0.70 | x0.64 |
| host | ES pays, fast Strike host (150%, +50% speed) | 1.90 | 1,976 | 9,010 | 84% | x0.49 | x0.50 |
| free hits | BEST without Echoing Strikes (A=0) | 1.03 | 1,075 | 5,092 | 95% | x1.74 | x1.59 |
| free hits | BEST + 5 Shades repeating each use (h = 3.5) | 1.03 | 1,075 | 4,875 | 95% | x6.95 | x6.45 |
| free hits | BEST + 4 triggered consumer spell hits/s (gated) | 1.03 | 1,075 | 4,875 | 95% | x8.54 | x8.27 |

At the PR 93 attack speed every pool ties: the build is speed-bound, not recovery-bound. The second pool matters because
it lets speed rise: with life alone, +100% speed floors life at 30% and stalls at x1.6; with ES paying, life stays at
86-95% and damage keeps rising with speed squared (x2.6 at +100%, x4.3 at +200%).

## Best build shape

- **Weapons:** two Hiltless (Giant's Blood). **Host:** the highest damage-per-use attack available (Worldcutter-class),
  with the owner-assumed consumer support. **Speed:** as much attack speed on the host as gear and tree allow.
- **Pools:** hybrid life ~6.5k plus as much ES as possible; **Prayers for Rain** body; ES recharge rate and faster
  start; keep life leech on life (two independent recovery streams). No Vaal Pact, no Atziri's Acuity.
- **Free hits:** Shades if the host can carry them, Echoing Strikes as filler, triggered consumer spells if spells count.
- **Ascendancy:** Blood Mage (Gore Spike rewards the full life this build keeps; Crimson Power adds the Prayers for Rain
  ES as life, which also raises the 8% bill and so B).
- **Defence:** better than PR 93: life stays near full and is the last pool; flasks and regen are not blocked.

## Gates (in order)

1. Hiltless self-damage is taken from Energy Shield first and still counts as Blood Loss. ES absorbing all damage first
   is the standard PoE2 rule; Blood Loss counting damage to ES is untested. If it fails, the ES route collapses to
   "drop Vaal Pact" (x1.6 at best).
2. Leech: poe2db keyword (one instance at a time) vs PoB's many-instance model. Under the keyword, the PR 93 build loses
   x4 and Vaal Pact must go. Test in game: leech rate while hitting fast at the instance cap.
3. Host attack speed: Worldcutter's real speed modifiers in 1.0.
4. A consumer support exists (owner assumption) and works on the chosen host.

## Comparison with PR 93 (read after ranking)

PR 93 (docs/build-hiltless-final.md) is two Hiltless on Worldcutter with Atziri's Acuity (Vaal Pact) and leech-only
recovery. Same host and copies, so this pass agrees on those two buckets independently. It differs on recovery and
speed: under the poe2db leech keyword the PR 93 shape drops to x0.24; this shape is **x2.6 (5 s window) at +100% host
speed, x4.3 at +200%, and x7-8.5 with Shades or triggered spells**, with life near full instead of an 84% minimum.

## Recommendation

Replace Atziri's Acuity and Vaal Pact with a hybrid ES setup and Prayers for Rain, then spend everything on host attack
speed. Test gate 1 first: it decides whether the build is x2.6-4 over PR 93 or only x1.6.
