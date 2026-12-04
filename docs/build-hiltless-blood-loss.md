# Hiltless self-Blood-Loss with Echoing Strikes at 12 afterimages, life stacking

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUEZ3w6txu5zmknVoqxKXQx7): "Explore a hiltless build with afterimages dialed to 12;
life stacking etc". Follow-up (cmsg_01RxGYnd78N9kMbbAJ5pWDhUGnPdceDZEYbg9ND7w2jxZj): "Worth double hiltless with giants
blood". Starts from finalist 1 of [beyond-intent-blind-1-0.md](beyond-intent-blind-1-0.md). Numbers:
`python -m pos_pipeline.sim_hiltless` (time-step sim, one target, 60 s). Tooltip arithmetic; untested 1.0 content.

## Sourced text (poe2db, fetched 2026-12-04)

- **Hiltless** (Arced Blade, 2H sword, 60-109 phys, 1.46 APS, req 27): 99% increased Physical Damage, 12% increased
  Attack Speed, "You are Blood-Soaked", "Skill that consume Blood-Soaked deal 4 to 8 Added Physical Damage per 10 Blood
  Loss you have", "Take Physical Damage equal to 8% of your maximum Life when you use an Attack", "Physical damage taken
  this way causes Blood Loss". Local average hit 168 (about 0.45x a good rare, guessed at 370).
- **Blood Loss** keyword: "All Physical damage over time taken by a target (including Bleeding) is accumulated as Blood
  Loss." Enemy-side payoffs (Herald of Blood, Herald of the Royal Queen, Bloodhound's Mark) read an accumulated total,
  which hints that Blood Loss is a running total rather than a decaying pool. No decay is stated.
- **Atziri's Acuity**: Leech 10% of Physical Attack Damage as Life, +100-150 life, 150-200% increased Armour, Vaal Pact,
  grants Herald of the Royal Queen.
- **Vaal Pact**: 50% more amount leeched, leech 67% less quickly, cannot recover life other than from leech, leech not
  removed at full life.
- **Echoing Strikes**: 2 afterimages + 1 per Frenzy consumed (A = 12 needs 10 Frenzy), 50% less damage with afterimages,
  Empowers the next Strike; 12.8 s cooldown, 0.8 s cast.
- **Leech limits** (PoB-PoE2 dev `Data/Misc.lua`, `Modules/Data.lua`): an instance recovers 2% of life/s (0.66% under
  Vaal Pact), one instance holds at most 10% of life, total leech is capped at 20% of life/s. Not checked in game.

**Consumer gap (unchanged):** no public skill "consumes Blood-Soaked". Blood Hunt is the only Strike Payoff that reads
Blood Loss, and it requires Spears, so it cannot be used with Hiltless. Herald of the Royal Queen consumes Bleeding on
enemies, not your Blood-Soaked. Until a consumer appears the added damage is dead text.

## First principles: what the scalar really is

Blood Loss on you is exactly the life you paid. Under Vaal Pact the only refill is leech, capped at r = 20% of life/s.
So in steady state:

    Blood Loss built per second <= r x L          (paid attack uses <= r / 0.08 = 2.5 per second)
    added damage per hit         = 0.6 x Blood Loss held
    Blood Loss held              = r L tau (decay) | r L t (no decay) | 0.08 L per paid use (reset on consume)
    DPS from Blood Loss          ~ 0.6 x r x L x tau x (hits per second that read it) x other multipliers

This corrects the blind pass, which had DPS ~ APS^2 x L x tau. Once the leech cap binds (at about 2.5 attacks/s, which a
Hiltless build reaches with ~+50% attack speed), more attack speed only drains life. The buckets that keep multiplying
are:

1. **Maximum life (L)**: linear. Cost and leech cap both scale with life, so life stacking is free on sustain and
   every 1% more life is 1% more added damage. Sim: 5k -> 8k -> 12k life gives 2.7k -> 4.1k -> 6.1k sword units/s.
2. **Blood Loss lifetime (tau)**: set by the game, not by the build. This is the decisive unknown.
3. **Free hits per paid use**: afterimages, Shades and extra hits within one use read Blood Loss without paying 8%.
   This is where A = 12 matters. Afterimage hits also open 12 leech instances, which fund the next attacks.
4. **Maximum leech rate (r)**: raises the paid-attack ceiling. In the sim it does not bind at 2.45 APS; it matters
   only with more attack speed.
5. Ordinary physical multipliers apply to the added damage as usual.

## Result (8,000 life, +50% attack speed, 150% Strike, A = 12, no Shades)

Sword units = % attack damage per second where 100% = one rare-sword hit. "vs rare" = the same Strike and Echo rotation
on a rare 2H sword (no cost). "vs Worldcutter" = against the Deadeye additive plan without Shades (11.3k / 3.5 = 3.2k),
which also counts Worldcutter's staging and Eclipse. Hiltless gets none of those here, so this column is conservative.

| case | uses/s | peak Blood Loss | sword units/s | vs rare | vs Worldcutter | min / avg life |
|---|---|---|---|---|---|---|
| reset, every hit consumes | 2.33 | 640 per use | 634 | x1.5 | x0.20 | 53% / 82% |
| reset, bank on a non-consumer, dump into the Echo Strike | 2.33 | 19,840 | 2,536 | x6.1 | x0.79 | 53% / 82% |
| same, afterimages see the bank already consumed | 1.53 | 16,640 | 359 | x0.9 | x0.11 | 30% / 39% |
| **decay, tau 4 s** | 2.33 | 6,517 | **4,148** | **x10.0** | **x1.28** | 53% / 82% |
| no decay, 20 s fight | 2.30 | 29,440 | 10,200 | x23.9 | x3.16 | 53% / 68% |
| no decay, 60 s fight | 2.33 | 89,600 | 30,861 | x74.4 | x9.56 | 53% / 82% |
| tau 4 s, life 12,000 | 2.33 | 9,775 | 6,126 | x14.8 | x1.90 | 53% / 82% |
| tau 4 s, +100% attack speed | 2.53 (capped) | 7,020 | 4,718 | x9.1 | x1.46 | 30% / 39% |
| tau 4 s, 0 afterimages | 2.08 | 6,515 | 2,909 | x8.6 | x0.90 | 30% / 51% |
| two Hiltless (Giant's Blood), tau 4 s | 1.20 | 7,135 | 5,125 | x12.3 | x1.59 | 30% / 40% |
| two Hiltless, no decay 60 s | 1.20 | 92,160 | 37,603 | x90.6 | x11.65 | 30% / 40% |
| two Hiltless, tau 4 s, 0 afterimages | 0.15 | 4,407 | 193 | x0.6 | x0.06 | 30% / 43% |

Reading:

- **The case decides everything.** Reset on consume: Hiltless is a weak weapon (x1.5), or a bank-and-dump build
  (x6) only if afterimages read the bank before it is consumed. Decay with tau ~4 s: about x10 over the same Strike on
  a rare, roughly matching the Worldcutter plan before giving Hiltless Eclipse or Shades. Break-even with Worldcutter
  is about tau = 3 s at 8k life. No decay: a true brake break, growing linearly with fight length (x24 at 20 s, x74 at
  60 s), and across a whole map if it does not reset on zone change.
- **Afterimages at 12 are worth about x1.4 at tau 4 s**, half from damage and half from the leech instances that let
  the build keep attacking. Echo only fires once per ~13.6 s, so it is not the main multiplier. The bank-and-dump case
  is the exception: it lines the Blood Loss bank up with the Echo cooldown, so all of it gets x7 (1 + 0.5 x 12).
- **Attack speed past ~2.5 uses/s is negative.** It only drains life to the attack floor.
- **Two Hiltless: not worth it** (x1.15-1.25). The leech cap halves paid attacks, which cancels the doubled damage per
  Blood Loss. A 16% attack can never be repaid by its own leech instance (capped at 10% of life), so the build lives
  only on afterimage leech: with 0 afterimages it collapses to x0.06. Life sits at 30-40%. Assumes both copies' lines
  stack and a Strike hits with both swords.

## Owner assumption: a support adds Blood-Soaked consumption

Owner 2026-12-04 (cmsg_01RxGYnd78N9kMbbAJ5pWDhU3Scvgdg5rbxrUCJKey7ZZE): assume a support can make a skill consume
Blood-Soaked. Then any skill is a consumer, and the best one is Worldcutter itself, so Hiltless simply replaces the rare
sword in the Worldcutter plan and keeps all of its other multipliers (staging, Eclipse, Shades, Echo). Worldcutter as
the only attack (0.55 uses/s at 2.67 s attack time, ~+50% speed, 2,060% per full hit), vs the same rotation on a rare:

| case | Blood Loss held | vs rare Worldcutter | after the support slot (~x0.8, guess) | min life |
|---|---|---|---|---|
| reset on consume | 640 per use | x1.5 | x1.2 | 92% |
| decay, tau 4 s | 1,760 | x3.1 | x2.5 | 92% |
| no decay, 60 s fight | 21,120 | x18 | x15 | 92% |

Slow uses mean few paid attacks: life never drops below ~92%, which removes most of the defence cost below. The fast
generic Strike holds more Blood Loss (6.5k at tau 4) but loses Worldcutter's per-hit size; at tau 4 the two land close
(generic x1.28 vs the plan before Eclipse and Shades; Worldcutter-Hiltless x2.5 on top of the full plan), so the
Worldcutter host wins once the plan's other multipliers are counted. Untested option: a fast non-consuming builder
between Worldcutter casts raises Blood Loss toward r x L x tau, at the cost of Worldcutter uptime.

### Two Hiltless on Worldcutter (owner 2026-12-04, cmsg_01RxGYnd78N9kMbbAJ5pWDhU4Z2nFb4sAnfQpBKjMYKMco)

With Worldcutter as the host the leech cap does not bind (0.55 uses/s x 16% = 8.8% of life/s < 20%), so the second copy
is not cancelled the way it is on a fast Strike: Blood Loss doubles and added damage per Blood Loss doubles (x4 on the
added part).

| case | one Hiltless vs rare WC | two Hiltless vs rare WC | gain | min / avg life (two) |
|---|---|---|---|---|
| reset on consume | x1.5 | x4.8 | x3.1 | 84% / 95% |
| tau 4 s | x3.1 | x11.1 | x3.5 | 84% / 95% |
| no decay, 60 s | x18 | x72 | x3.9 | 84% / 95% |

Catch: a 16% use can never be repaid by its own leech instance (10% of life cap), so sustain rests on Echo's 12
afterimage leech instances per cycle. With 0 afterimages the build falls to 0.15 uses/s with life at the 30% floor. So
Frenzy supply for A = 12 (the plan's binding gap) becomes a survival requirement, not just damage. Shade hits that leech
would ease it (not modelled). Assumed, not checked: both copies' added-damage and self-damage lines stack (global, not
"with this weapon"); Worldcutter is usable while dual wielding two 2H swords; Giant's Blood unchanged at 1.0 (its
attribute penalty is not modelled).

## Defence cost

With Vaal Pact and 8% per attack, life averages 82% and dips to 53% in the best case, with no flasks and no
regeneration. Any pause in hitting (phase change, untargetable boss) stops recovery. Against the goal of surviving all
endgame content without death, that is a large cost, partly offset by Atziri's Armour and the +life from stacking.
Rule: stop attacking at ~30% life (the sim's floor), and treat untargetable phases as no-attack windows.

## Gates and tests (in order)

1. **Consumer exists** (Dec 7 patch notes, then poe2db): a sword-usable skill or support that consumes Blood-Soaked.
   No consumer means no build.
2. **Decay** (in game, 1 minute): attack a dummy 10 times, read Blood Loss; wait 5 s, read again; use the consumer,
   read again. Gives tau and whether consuming resets it.
3. **Afterimages read Blood Loss** (only matters in the reset case): Echo + consumer on a dummy; afterimage hit size
   with and without banked Blood Loss.
4. **Afterimages pay 8% or not**: life after one empowered use with A = 12. If they pay, the build dies (104% life).
5. Leech cap and instance size at 1.0 (PoB values are pre-1.0).

## Recommendation

Keep Worldcutter on a rare sword as the main plan. Under the owner's support assumption, the upgrade is Hiltless as
the Worldcutter weapon (about x2.5 at tau 4 s, x15 with no decay, life stays above ~90%). Otherwise it becomes the upgrade only if gate 1 passes and gate 2 shows
tau >= ~3 s or no decay; with no decay it dominates (x3-10 over the plan). Build around maximum life, not attack
speed, and keep A = 12 for its leech as much as its damage. One Hiltless, not two.

Not modelled: Eclipse, Shades, crit and Worldcutter-style staging on the Hiltless build (all would lift it); boss
damage taken while low; Frenzy supply for A = 12 (the binding gap in
[ascendancy-worldcutter.md](ascendancy-worldcutter.md)); a consumer with several hits per use (each would read the
same Blood Loss for one 8% cost, likely the biggest upside after tau).
