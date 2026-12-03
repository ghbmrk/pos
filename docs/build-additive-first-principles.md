# Ground-up 1.0 build assuming additive cloning

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUVrJqwWbbwu4yBn2K4jnUmw): take additive cloning as given (one use = 1 + 0.5 x
afterimages + 0.5 x Shades, not a product) and design a build from first principles. Numbers:
`python -m pos_pipeline.sim_whirl`. All 1.0 content is untested; tooltip arithmetic only.

## Answer

- **Under additive cloning, copies stop compounding.** Each Shade or afterimage adds half a hit. They are capped by
  the Shade limit and Frenzy, so they top out around x8-10, and they need a 2H Strike plus a weapon swap.
- **One scalar in public 1.0 text still multiplies itself: maximum Darkness (D).** Under Eclipse every Whirling Blades
  throw Ambushes at max Darkness. D then appears in three places:
  - knife count: (20 + D) x 1.35 while dual wielding;
  - Ambush: 1 + 0.03 D more per knife;
  - Eclipse window: grows with D, but only logarithmically.

  Damage per throw rises with D squared, and Grim Bargain's x1.1 on counted Darkness becomes x1.2. No copy is
  involved, so the cloning question has no effect on this engine.
- **The engine's value hinges on D.** At the public default (D = 30) it does about 0.2x the additive Worldcutter
  plan. It breaks even at about D = 90 and does x2.7 at D = 164. Max-Darkness sources are not in public 1.0 text yet.
  The patch notes, due about Dec 4, decide this.
- **Recommendation (a judgement, not a fact):** take the dual-dagger "Darkness spiral" below as the target build, and
  only commit if 1.0 gives D of 90 or more. Otherwise keep the Worldcutter line from
  [ascendancy-worldcutter.md](ascendancy-worldcutter.md) at about 11.3k sword units/s additive. Settle it with the
  first test below.

## 1. Forced family coverage (what each family scales on, under additive)

| Family | Scalar | Appearances / bound | Verdict under additive |
|---|---|---|---|
| Copies (Shades, afterimages) | bodies | 1 each, +0.5 per body; Shade limit 3-4, Frenzy | linear, about x8-10 max |
| Triggers (Shadow Assault dash per Shade per afterimage) | A x S | product of two small capped counts; needs a sword-to-dagger Empower swap | bounded; kept as a side note |
| **Darkness (Whirling Blades under Eclipse)** | **D** | **knives, Ambush, window; capped only by max D** | **quadratic; chosen** |
| Sacrificial flames (Oro's Infernal Step) | F | strikes per use x per-flame damage | quadratic, but price, replay and cap unknown (prior plan; [sim-oro-infernal-step.md](sim-oro-infernal-step.md)) |
| Traps per Detonate under Ambush | N, D | N x (1 + 0.03 D): two separate scalars | product of two bounded counts |
| Impale | stacks | cap 60, one extracted per hit | about x2 constant (included below) |
| Rage | Rage | 1% per point, evicts Darkness | conflicts with D; only its max-bar may help (test 2) |
| Cooldown count (Uhtred's) | distinct cooldowns | linear, about x2.2 | marginal |
| Bells (Ako's Answer) | bells x events | per-bell shockwave cooldown | bounded ([ako-bells-x-copies.md](ako-bells-x-copies.md)) |
| Pack size (Whispers of the Damned) | linked enemies | zero on a lone boss | Breach only |

Only Darkness and flames compound on a single scalar. Flames were the previous plan, and Oro's price is unknown. So
this pass builds on Darkness.

## 2. The build: Darkness spiral (dual daggers)

| Slot | Choice | Why (term it moves) |
|---|---|---|
| Main | Whirling Blades | D appears twice per throw; spiral also clears packs |
| Buff | Eclipse | every throw counts as expending max D, and the pool is not actually spent |
| Spirit | Grim Bargain | x1.1 counted D (x1.2 on the throw); +5 Darkness per crit gives uptime |
| Engulf | Null Trap (5 s cooldown, 6 s debuff) | each impale on the Engulfed boss gives 1 Darkness: uptime +5 points |
| Mobility / defence | Shroud + Conceal | Stealth, +10 Darkness, a 97%-life Shade decoy (Eclipse pauses its duration) |
| Defence (test) | Cloak of Darkness: "10 Guard per Darkness consumed" | about 1,000 Guard at D = 100 if Ambush throws outside Eclipse really consume |
| Weapons | two daggers | x1.35 knives; no swap, so Golem Hunger-type item stats stay live |
| Passives and ascendancy | every max-Darkness source first, then crit, then hit damage | D is the squared term; crit only moves uptime |

Shades add nothing to damage here, because Whirling Blades isn't a melee attack. They stay as decoys only.

## 3. Numbers (sim_whirl, 120 s single boss, Glory banked)

Units: % dagger attack damage per second. Sword units = x0.5 (a guess at a dagger hit vs a rare 2H sword hit). The
comparison point is 11.3k sword units/s: Worldcutter, Deadeye, additive (the prior thread's model).

| max D | per Eclipse throw | uptime | window | sword units/s | vs Worldcutter |
|---|---|---|---|---|---|
| 30 (public default) | 6,640% | 82% | 9.6 s | 2,410 | x0.21 |
| 60 | 16,136% | 85% | 11.8 s | 5,965 | x0.53 |
| 100 | 35,195% | 87% | 13.0 s | 13,010 | x1.15 |
| 164 (Rage-bar max plan, if shared) | 80,902% | 88% | 14.2 s | 30,101 | x2.66 |
| 300 | 240,195% | 89% | 16.4 s | 92,159 | x8.2 |

Break-even D against Worldcutter: 91 by default. It is 61 if 60% of knives hit the boss, 171 if only 15% hit, 141 if
impale is ignored, and 133 without Grim Bargain.

What barely matters: Engulf (82% vs 77% uptime), Glory building during Eclipse (+15%), crit 0.3 vs 0.6 (about -20%).
What decides it: whether Eclipse's "count as expending" adds knives. If it doesn't, the engine is x0.1-0.5 at any D.

## 4. Where D could come from (none confirmed)

| Source | D | Chance (subjective) | Status |
|---|---|---|---|
| Default | 30 | sourced | poe2db Darkness keyword |
| Grim Bargain | x1.1 counted | sourced | included in all rows |
| 1.0 Shadow tree / ascendancy "increased maximum Darkness" | unknown | the stat exists (Acolyte small nodes: "10% increased maximum Darkness") | patch notes about Dec 4 |
| Rage-bar sharing (Primal Hunger, Battle Trance, Anger Management, Craving Slaughter) | 60-164 | about 0.3 ([rage-darkness-lever] memory) | test 2 |
| Acolyte of Chayula pool (100 + 10 per level, x chaos res) | about 2,050 | about 0.1 | Acolyte text names "maximum Darkness"; may be a separate pool |

## 5. Tests, in order (each is one action in game or one read of the patch notes)

1. **Patch notes, Dec 4:** list every "maximum Darkness" stat in the 1.0 tree and Shadow ascendancies; add them up.
   If the total is under about 90, stop here and keep Worldcutter.
2. **Count clause:** under Eclipse, count Whirling Blades knives. 27 means the clause doesn't feed the knife count
   (engine dead). 67 or more means it does.
3. **Hit share:** the fraction of the spiral that hits a large boss at melee range (sim range 0.15-0.6).
4. **Rage bar:** take Battle Trance alone and check whether the Darkness cap moves from 30 to 38.
5. **Acolyte pool:** as Acolyte, check whether Ambush damage counts the 100+ pool.
6. **Cloak of Darkness:** does an Eclipse throw grant Guard, or only a real Stealth Ambush?

## 6. Side note: the trigger route that survives additive

Under Eclipse, Shadow Assault always performs its Final Strike. That makes a Shade, and every other Shade repeats a
177% dash. Rough hand calculation, 4 Shades, D = 30: 78% + 5 x 177% + 4 x 39% = about 1,120% per use x1.99 Ambush,
about 2k sword units/s. That is the same order as Whirling Blades at D = 30, and it doesn't grow with D beyond the
Ambush term. It's not chosen.
