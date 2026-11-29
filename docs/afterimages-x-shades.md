# Afterimages x Shades on one skill use

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUQPTZCqAiG2PcZBmwXz6qay): "Goal is to maximally multiply via afterimages and
shades in tandem". Numbers: `python -m pos_pipeline.sim_tandem` (tooltip arithmetic). Everything is untested 1.0
content.

## The rule that makes them multiply (sourced)

poe2db keyword "Shade" (1.0 text, fetched 2026-11-29):

> Shades cannot move and will not act on their own, but Ambushing with a Melee Attack will cause your Shades to also
> perform that Attack if they are in range of a target. When a Shade performs your Skill, their portion deals 50% less
> damage, but is otherwise identical to the portion you perform and is part of the same Skill use. [...] The damage
> penalty only applies to Skills you are also performing. [...] You have a default Shade Limit of 3.

Echoing Strikes empowers "your next Strike" to create afterimages "that use that same Strike". If each Shade's portion
is "otherwise identical" and "part of the same Skill use", then each Shade's portion is also empowered and makes its
own afterimages. One use is then

**copies = (1 + 0.5 A) x (1 + 0.5 S)**, with A = 2 + Frenzy consumed (x1.5 per charge with Deadeye's Thrilling Chase)
and S = Shades in range.

If instead the empowerment is a buff spent on your own portion, the Shades' portions are plain and the gain is
additive: 1 + 0.5 A + 0.5 S. The text favours the product reading. This is a judgement, and it is the first test below.

What is needed for Shades to copy anything at all:
- **Ambush.** Eclipse makes every Attack "count as being used from Stealth", so every melee attack Ambushes.
- **Shades in range of the target.** Shades can't move, so they have to be placed next to the boss. Shadow Assault's
  final strike "causing any other Shades you have to teleport to the target" does this.
- **Shades alive.** The default duration is 6 s, and Eclipse pauses it ("Shades' durations are paused").

There is no loop. "Next Strike" is spent by the use, and Shades copy only melee Attacks, not the Echoing Strikes spell.
The total is bounded, so the work is to raise A and S.

## Numbers (one use, % attack damage before generic scaling)

| case | afterimages | Shades | copies of one use | Worldcutter use | Shadow Assault use |
|---|---|---|---|---|---|
| Echo only (no Shades) | 14 | 0 | x8.0 | 16,482% | 395% |
| Shades copy the plain strike (additive) | 14 | 4 | x10.0 | 20,603% | 4,074% |
| **Shades copy the empowered use (product)** | 14 | 4 | **x24.0** | **49,447%** | 4,765% |
|   stages multiply | 14 | 4 | x24.0 | 91,382% | 4,765% |
|   +4 max Frenzy (F=12) | 20 | 4 | x33.0 | 67,990% | 6,551% |
|   3 Shades (Golem Hunger lost on swap) | 14 | 3 | x20.0 | 41,206% | 3,672% |
|   6 Shades (2 more limit, unknown source) | 14 | 6 | x32.0 | 65,929% | 6,950% |

Assumptions: 8 max Frenzy with Thrilling Chase, Worldcutter at 3 stages (L20, 20% quality), Shadow Assault at L20
(about 1.4x its L13 numbers), and the Golem Hunger dagger at about 0.45x a good 2H sword base.

## Levers, ranked

At F=8 with 4 Shades, **+1 Shade is worth x1.167 and +1 max Frenzy x1.094** (that is +1.5 afterimages with Deadeye).
The smaller factor gains more from each step, so the Shade side is the better lever.

1. **Shade limit.** The default is 3. The only known source of more is Golem Hunger "+1 to Shade Limit". Golem Hunger
   is a dagger, and Worldcutter needs a 2H sword in the active weapon set. If the limit drops when you swap, the result
   is x20, not x24. No other Shade-limit source is in the public 1.0 text; check the Shadow ascendancies when they are
   published.
2. **Shades in range.** Every Shade out of range loses 1/(1 + 0.5 S) of the total. Teleport them onto the boss with
   Shadow Assault right before the swap. Worldcutter's +1.3 m range and long cleave help.
3. **Max Frenzy.** Linear: +0.75 copies per charge with Deadeye, before the Shade factor. Frenzy gain speed doesn't
   matter for one use.
4. **The 50% Shade penalty "only applies to Skills you are also performing".** A Shade-only action is at full damage.
   Shadow Assault's Shade Dash is one: each final strike sends every Shade to dash. If afterimages and the Shades'
   copies also send the dashes, the dash count is A x S or more. The upper bound is about 35,000% in sword units, which
   is still below the Worldcutter product (49,000%) because of the dagger's weaker base and Shadow Assault's small
   numbers. So it is the fallback if the product reading fails, not the main route.

## Sequence (Worldcutter route)

1. On the dagger set (Golem Hunger), use Shadow Assault until you have 4 Shades. Its last final strike teleports them
   onto the boss.
2. Cast Eclipse. This pauses the Shades and makes every attack an Ambush. Max Frenzy should already be full.
3. Swap to the 2H sword, cast Echoing Strikes, channel Worldcutter to 3 stages, release.
4. Expected copies: x24 (x20 if the swap drops the fourth Shade).

## 1.0 tests (in order)

1. **Product or sum.** Echoing Strikes at 0 Frenzy (2 afterimages), 1 Shade under Eclipse, one plain melee Strike on a
   dummy. Count hits: 4 means additive, 6 means product.
2. **Shade limit after a swap.** 4 Shades on the Golem Hunger set; swap to the sword; count Shades.
3. **Range.** Do Shades placed by Shadow Assault reach the boss with a copied Worldcutter?
4. **Stage copy.** Do afterimages and Shade portions release at the stage you released at?
5. **Shadow Assault dashes.** With Echoing Strikes on Shadow Assault, count Shade dashes per use (1 x S, A x S or more).
6. **Empower survives a weapon swap** (Echoing Strikes on the sword, strike on the dagger: Shadow Assault route only).
