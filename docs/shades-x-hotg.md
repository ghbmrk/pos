# Shades x Hammer of the Gods (blind pass, 2026-12-05)

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUWt2DTomsvbsCg9DA2EP7T8): explore Shades x HotG. Owner constraint
(cmsg_01RxGYnd78N9kMbbAJ5pWDhUT6EsEB9kRXwenY36vk3JVS): **no Glory from stuns**. Theory only; all numbers are tooltip
arithmetic under the readings stated. Run blind: no earlier Shade docs read before ranking.

## Readings (stated, not tested)

- **HotG = Hammer of the Gods, the mace Slam skill gem** (poe2db, 0.2.0+ text), not a unique item. Attack, AoE, Melee,
  Slam, Duration. Lv 20: 1529% attack damage, 50% base attack speed, requires 20 Glory, impact radius 2.4 m,
  Hammerfall duration 2.5 s, can't be evaded, dual wield = both weapons 30% less. Quality: up to 50% chance to not
  consume Glory. 0.2.0e: Glory not consumed if interrupted. Needs a 1H or 2H mace; assume any non-mace weapon in the
  other hand disables it, so the build is 2H mace.
- **Shade rule (poe2db keyword):** Ambushing with a Melee Attack makes each Shade in range of a target perform that
  Attack; Shade portion 50% less damage; part of the same Skill use; damage is dealt by you; penalty only applies to
  Skills you are also performing. Default limit 3, duration 6 s (Skill Effect Duration). Shades can't move.
- **Ambush** = attack used from Stealth; 3% more damage per Darkness (dev demo figure). Using any skill breaks
  Stealth, so outside Eclipse there is one Ambush per Stealth entry.
- **Eclipse** (any martial weapon, so mace OK): 100 Glory from gaining Darkness; while active every Attack counts as
  used from Stealth and expends maximum Darkness; Shades paused, can't expire. After 4 s Darkness drains 6/s, +40%
  per second. Window: about 7 s at 30 max Darkness, about 9.5 s at 100.
- **Glory (poe2db keyword):** per skill; lose 2/s after 15 s without gain; **no Glory gain for a skill while any
  instance of it is active** (here: the 2.5 s Hammerfall). Assumed: HotG max Glory = its requirement.
- Shade copies inherit the use's Glory payment (same Skill use), so **Shades multiply damage per Glory paid**.

## The one scalar and its buckets

Scalar: a single HotG impact on the boss (all Shade hammers fall on the same target, 2.4 m AoE, so all portions land).

| Bucket | Source | Value (most likely) | Type |
|---|---|---|---|
| Shade portions | limit S, Ambush | 1 + 0.5S = x2.5 (S=3), x3.0 (S=4) | more |
| Ambush | Darkness D (Eclipse expends max) | 1 + 0.03D = x1.9 (D=30), x4.0 (D=100) | more |
| Zerphi's Infamy | Lineage support | x1.5 (50% more), +50% AoE, Glory req 50 | more |
| Thrill of the Fight | anoint | +60% inc attack damage (pools with other inc, ~x1.1) | inc |
| Crit | removed from tree at 1.0 | ignore; build is non-crit | - |

Per Glory-paid use at S=3, D=30, with Zerphi: 2.5 x 1.9 x 1.5 = **x7.1 vs a plain HotG**. At D=100: x15.

## Glory without stuns (owner rule)

Cost side (per use, 50 Glory with Zerphi, 20 without):
- Not consume: gem quality 50% + Everlasting Glory 15% = p 0.65 (assumed additive; same stat). Expected chain from one
  full bank = 1/(1-p) = **2.86 uses**.
- Retain 40% on use: Runefather's Alloy (mace augment) 60-75% + Ulaman's (amulet) 20-30%. If additive, 100%, so a
  consumed use leaves 40%; refill need = 60% of requirement (30 with Zerphi, 12 without).

Income side (all count as "gain", so all blocked while a hammer is up):
- **Quipolatl's Thesis** (helmet augment): a random Glory skill gets 50% of its max when your Marks activate. With
  HotG and Eclipse as the two Glory skills, each activation is a coin flip: HotG +25 (Zerphi) or Eclipse +50. Two
  HotG hits on the coin refill it; two Eclipse hits refill Eclipse's 100. Strongest non-stun source; rate = mark
  activation rate (unknown at 1.0; parameter m).
- **Zerphi's Infamy:** 5% of Life spent on other skills; 30 Glory refill = 600 life spent, / (1 + inc gen).
  Increased Glory generation available: Vorana's 85%, Rune of Renown 50%, Grold bonded 30%, Amanamu 20%, Knight of
  Tarcus 15% (about +200%), so about 200 life spent per refill.
- Glorious Anticipation: 1 per 2 s per rare/unique in Presence (x3 with gen) = 1.5/s on a boss.
- Glorious Carnage: 1 per kill (maps only).
- Fury of the King (talisman) is a weapon, so excluded with a 2H mace.

Result: with any of the first two, refill time is about 1-2 s after the hammer ends, so **Glory is not the binding
brake**. Sustained HotG rate is about one Glory-funded chain (2.86 uses) per (2.86 x 1.2 s attack + 2.5 s hammer + ~1.5
s refill) = about 0.4 uses/s, near half the attack-speed limit. Less Duration on HotG shortens the block window
(Shades are paused under Eclipse, so they don't pay for it there).

## The binding brake: Ambush uptime and Shade supply

- Inside Eclipse every HotG is an Ambush: full x7.1. Outside, one Ambush per Stealth entry, so most uses get x1.5
  (Zerphi only).
- Eclipse needs 100 Glory (Darkness gains, or Quipolatl coin flips) **and** Darkness to burn. Darkness refill rate is
  unpublished; it decides Eclipse uptime u.
- Shade supply with a 2H mace: no mace skill makes Shades. Sources are a dagger weapon-swap set (Shades persist
  after swap, paused under Eclipse) and Scapegoat (no weapon; being Hit makes a Shade, 3 s cd; assumed Infiltrator).

Sustained multiplier vs plain HotG = Zerphi x [u x 2.5 x Ambush + (1-u)] = 1.5 x [1 + u x (4.75 - 1)] at D=30.
u = 0.3: x3.2; u = 0.5: x4.3; u = 1: x7.1.

### Stealth without Eclipse (owner, cmsg_01RxGYnd78N9kMbbAJ5pWDhU7Z6bT6KoZUd9gfLgGLapdd)

Source (poe2db): the persistent **Shroud buff** (25 Spirit, no weapon): "Gain Stealth after not using Skills or being
Hit for a short time"; base skill effect duration 3 s (read: the idle wait). Hit damage you deal or take breaks
Stealth. Conceal on it: +10 Darkness per Stealth entry.

Why it fits HotG: the Glory economy already forces a pause after each hammer (2.5 s no-gain window), so the idle wait
mostly overlaps time HotG could not use well anyway. Loop: Ambush HotG (1.2 s) -> hammer lands, Stealth breaks -> idle
3 s (2.1 s with Less Duration socketed in the Shroud buff only, so Shade duration is untouched) -> Stealth -> next
Ambush. Every Glory-paid use in this loop gets the Shades.

- Rate: 1 / (1.2 + 3) = 0.24 to 1 / (1.2 + 2.1) = 0.30 Ambushed uses/s. Glory need of 1 use per 3.3-4.2 s is met by
  the non-stun income above; not-consume procs are saved, not chained (a chained use is not an Ambush).
- Per use: 2.5 (Shades) x 1.3 (Ambush on ~10 Darkness from Conceal per entry, read: a normal Ambush spends current
  Darkness) x 1.5 (Zerphi) = x4.9.
- Plain HotG baseline on the same Glory economy: about 0.4 uses/s x 1.
- Outside Eclipse: 0.24-0.30 x 4.9 = 1.2-1.5 vs 0.4, so **x2.9-3.7** (was x1.5).
- Blended with Eclipse windows (0.4/s x 7.1 inside): u = 0.3: **x4.5**; u = 0.5: x5.2; u = 0 (no Eclipse at all):
  x2.9-3.7.
- New gate: Shade supply outside Eclipse. Shades last 6 s; the loop needs about 3 alive. Scapegoat triggers on being
  Hit, which also resets the idle timer, so the dagger swap set (Shade skills) refills them between hammers. Global
  increased Skill Effect Duration keeps Shades longer but also lengthens the idle wait, so scale it locally.
- Defence bonus: in Stealth, enemies lose track of you (most Uniques lash out blindly), on top of the decoys.

### Shroud attack on the dagger swap set (owner, cmsg_01RxGYnd78N9kMbbAJ5pWDhUY2ZUoz7L51qdYgonkGB4pQ)

Source (poe2db): Shroud (Attack, needs Dagger, 7 s cd, 81 mana): dash, **enter Stealth**, Trigger a Shade at your
previous location (97% of your life); "can be used while using other Skills to interrupt them"; kills reset the
cooldown while not in Stealth. Cooldowns don't recover in Stealth.

- Instant Stealth: one Ambush every 7 s with no idle wait, on top of the idle loop. Boss rate: idle loop 0.24-0.30/s
  becomes about 0.30-0.36/s (one wait in each 7 s skipped), so outside Eclipse **x3.6-4.4** (was x2.9-3.7). Maps: kill
  resets make it near every pack.
- Shade supply: +1 Shade per 7 s with high life, which covers about half the 6 s-duration upkeep for 3 Shades; the
  rest from the other dagger-set Shade skill between hammers.
- Self-interrupt (refines brake-break 1): Shroud is a built-in way to interrupt HotG, and interrupted HotG keeps its
  Glory (0.2.0e). It only pays if the hammer is already summoned when the interrupt lands. Most likely reading: the
  hammer and the Glory spend happen on the same frame, so the cancel either loses the hammer or keeps the spend.
  p about 0.1, now with a concrete trigger once per 7 s (x2 that use's Glory efficiency if it holds).
- Cost: the auto weapon swap per Shroud (~0.25 s) and Stealth pausing the 7 s cooldown, so the real cadence is
  7 s + time spent in Stealth.

## Opener (no boss setup)

Pre-fight, self only: bank HotG 50 and Eclipse 100 (Glory keeps for 15 s after last gain), make 3 Shades on the
dagger set, swap to mace. On the boss: Eclipse (0.75 s cast), then chain HotG. Expected 2.86 uses x 7.1 = **about 20
plain-HotG hits in about 4 s**, with no stun, armour break or ramp on the boss. Gate: arena entry within ~15 s of the
last Glory gain, else Glory decays at 2/s.

## Brake-breaks ranked (PvP vs devs)

1. **Interrupt clause x Shade portions (speculative, p about 0.1).** If Shade copies start at use start and finish
   when your own use is interrupted (Glory refunded by 0.2.0e), the Shades perform a skill you are no longer
   performing, so the 50% penalty drops off. Result: free full-damage Shade hammers (S x Ambush per cast) at attack
   speed with zero Glory, inside Eclipse. Most likely reading: Glory and copies both trigger at the release frame,
   so this fails.
2. **Quipolatl's Thesis feeds Eclipse too.** One Mark source refills both Glory skills, so Eclipse's 100 Glory needs
   no Darkness gains; only the Darkness pool limits re-casting. This is the most likely real gain: it raises u.
3. **Not-consume ceiling.** Known sources sum to 65%. Any 1.0 source of +35% makes HotG Glory-free; then the build is
   attack-speed bound and the Glory block window vanishes. Watch item at repin.
4. **Less Duration on HotG** cuts the 2.5 s no-gain window with no Shade cost under Eclipse.
5. No gain > 1 loop found under the most likely reading: every Glory income is blocked while a hammer is up, and
   HotG's own hits cannot feed it (owner rule removes stuns; Mark hits from HotG land during its own instance).

## Defence

- Decoys: enemies target Shades as if you; with S=3 and even targeting, 25% of targeted attacks reach you. Scapegoat
  re-makes Shades on being Hit (3 s cd), so the decoy layer persists outside Eclipse without the dagger set.
- Not covered: arena-wide and ground damage. A Str-heavy 2H mace on a Dex/Int class stretches the tree, so armour or
  evasion investment competes with damage. **Verdict: below meta-level defence without heavy gear investment.**

## Verdict

- Facts: Shades multiply damage per Glory paid (same Skill use); Glory gain is blocked while a hammer is up; with
  the not-consume and retain mods, non-stun Glory (Quipolatl's Thesis, Zerphi life spend) is enough.
- Recommendation: Shades x HotG is a **strong opener** (about 20 HotG-equivalents in ~4 s, no boss setup) with
  **sustained x3.5-5**: x3.6-4.4 from idle Stealth plus Shroud alone, about x5 with 30% Eclipse uptime. Buckets multiply
  (Shades x Ambush x Zerphi on one hit) but nothing compounds; it does not clear the owner's "huge compounding" bar
  unless brake-break 1 or 3 holds. Not worth a full build now; re-check the not-consume sources and Darkness refill
  at repin.

## Bottleneck ladder (owner, cmsg_01RxGYnd78N9kMbbAJ5pWDhUGowQCGLypLUG3gePdauYU2)

Method: fix whichever constraint binds, recompute, repeat. Boss, sustained, vs plain HotG at 0.4 uses/s on the same
Glory economy. Cycle T = max(attack a + Stealth idle t_s [+ Mark cast 0.3 s], hammer block h + Glory cost / income).
Source: Compressed Duration II = 35% less Skill Effect Duration on the supported skill (poe2db), so it is applied
locally and never touches Shade duration.

| Step | Binding before the fix | Fix | T (s) | Per use | vs plain |
|---|---|---|---|---|---|
| S0 | Glory (h 2.5 s + 4.2 / 1.5 per s) | start: passive Glorious Anticipation only | 5.30 | 3.25 | x1.5 |
| S1 | hammer block | Compressed Duration II on HotG: h 2.5 -> 1.63 s | 4.43 | 3.25 | x1.8 |
| S2 | Glory income | Zerphi on HotG + a life-cost Mark cast in Stealth (Marks don't break Stealth): ~15 Glory lump per cycle covers 10.5 expected cost | 4.50 | 4.88 | x2.7 |
| S3 | Stealth idle 3 s | Compressed Duration II on the Shroud buff: 1.95 s; Shroud attack every 7 s | 3.00 | 4.88 | x4.1 |
| S4 | attack time 1.2 s | attack speed to 0.8 s | 2.65 | 4.88 | x4.6 |
| S5 | Shade upkeep (below) | Eclipse as a Shade bank | - | - | - |
| S6 | Shade limit L | raise L (owner: increasable) | - | 1 + 0.5L | linear |

Inside Eclipse (every use an Ambush, max Darkness 30, not-consume chains usable): Glory binds, T = (2.86 x 0.8 +
1.63 + 0.3) / 2.86 = 1.47 s per use, per use 7.1, **x12 at L=3, x17 at L=5, x24 at L=8**.
Outside Eclipse at S4: x4.6 / x6.4 / x9.2 at L = 3 / 5 / 8, **if** L Shades are kept alive.

S5, Shade upkeep outside Eclipse: Shades last 6 s; keeping L alive needs L/6 creations per second. Boss sources: Shroud
attack 1 per 7 s; Scapegoat (being Hit, 3 s cd) and dagger-set Shade skills both reset the Stealth idle timer. Kept
alive without Eclipse: about 1-2, so outside numbers fall to about x3.2 at any L. Fixes, in order: more duration on
the Shade-making skill only (needs about L x 7 s for Shroud alone: 21 s at L=3); then treat Eclipse as the bank,
since paused Shades persist until killed. The final wall is therefore **Eclipse uptime = Darkness income and pool**,
then L.

Still no gain > 1 loop on bosses: every fix shortens a fixed delay or raises a linear cap. The closest thing to
compounding is the Eclipse bank: Shades made during one window stay, so the next window starts at L.
