# Infiltrator vs Deadeye vs Smith of Kitava: Worldcutter on a rare 2H sword, no Oro's

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUSNLbUUtTVyZDqvEMUCHiGW): "Run infiltrator vs deadeye vs smith". Context: Oro's
price is unknown, so the main plan is Sand Stance Worldcutter on a rare 2H sword under Eclipse with Shades, and Oro's is
the upgrade (cmsg_01RxGYnd78N9kMbbAJ5pWDhUT6q5zXAiRdUedxYpdxyNSY). Rage is ruled out because it fights Darkness for
the bar, so Blood Rage is out. Numbers: `python -m pos_pipeline.sim_ascend`. This is tooltip arithmetic and untested.

**Unit.** % attack damage per second on one target. All three hold the same sword, so the weapon cancels out.
Shades (5: base 3, plus Dissimulation and Deceptive Coin from the main tree) and the product rule for copies are the
same for all three. Shades copy your attacks only when they Ambush; Eclipse makes every attack count as from Stealth,
so every attack Ambushes. Shades are created by Shadow Assault (dagger set, Golem Hunger +1 limit) or, for Infiltrator
only, by Scapegoat when you are hit. Golem Hunger's +1 limit is an item stat, so it most likely applies only while the
dagger is held: on the sword set the limit is 5 (owner suspicion, same rule as Oro's per-flame fire). The "without Shades" column shows how much of the total the Shades carry (x3.5).

**Frenzy without Oro's.** The only source left is Sniper's Mark: 1 Frenzy per crit activation, 6 s cooldown.
- Deadeye's Called Shots applies the Mark "every five seconds". When the Mark is consumed it goes to *another* enemy,
  so on a lone boss it doesn't come back faster (PoB stat descriptions).
- Avidity: 50% chance for an extra charge. Thrilling Chase: 50% chance to double the consumed benefit.
- Sand Scour spends 1 Frenzy per Echoing cycle to enter Sand Stance.

**Correction to earlier replies.** Expert Planning's "+1 Cooldown Use" is treated as a stored use that recharges one at
a time. That gives one more burst, not twice the rate. The earlier "Echoing x2" figures (355k and 430k) doubled the
rate and assumed Oro's-level Frenzy, so they are superseded. The parallel-recharge reading is shown as its own case.

## Result

| ascendancy | case | Frenzy/cast | afterimages | empowered uses/min | Shades | burst (one use) | %/s | %/s without Shades |
|---|---|---|---|---|---|---|---|---|
| Infiltrator | Sniper's Mark only (default) | 1.1 | 3.1 | 6.1 | 5 | 35,230% | 11,318% | 3,234% |
| Deadeye | Sniper's Mark only (default) | 2.8 | 6.3 | 4.7 | 5 | 53,603% | 12,322% | 3,521% |
| Smith of Kitava | Sniper's Mark only (default) | 1.1 | 3.1 | 4.7 | 5 | 41,066% | 12,690% | 3,626% |
| Infiltrator | Infiltrator, stored uses recharge in parallel | 0.1 | 2.1 | 12.2 | 5 | 28,962% | 11,915% | 3,404% |
| Deadeye | Deadeye, hand-cast Mark also sits on the boss | 6.0 | 11.1 | 4.7 | 5 | 81,809% | 14,526% | 4,150% |
| Deadeye | Deadeye, no Sand Stance Frenzy cost | 3.8 | 7.8 | 4.7 | 5 | 62,417% | 13,011% | 3,717% |
| Smith of Kitava | Smith, Glory edge removed (Eclipse uptime equal) | 1.1 | 3.1 | 4.7 | 5 | 35,230% | 10,887% | 3,111% |
| Infiltrator | Infiltrator, Eclipse uptime already full (Smith's Glory edge worth nothing) | 1.1 | 3.1 | 6.1 | 5 | 41,066% | 13,193% | 3,770% |
| Deadeye | Deadeye, Eclipse uptime already full | 2.8 | 6.3 | 4.7 | 5 | 62,482% | 14,363% | 4,104% |
| Infiltrator | max plan: + Opiloti's core, Kraityn idol, Combat Frenzy | 6.1 | 8.1 | 6.1 | 5 | 64,485% | 14,290% | 4,083% |
| Deadeye | max plan: + Opiloti's core, Kraityn idol, Combat Frenzy | 8.0 | 14.0 | 4.7 | 5 | 99,084% | 15,876% | 4,536% |
| Smith of Kitava | max plan: + Opiloti's core, Kraityn idol, Combat Frenzy | 7.1 | 9.1 | 4.7 | 5 | 82,109% | 15,897% | 4,542% |
| Deadeye | max plan + Golem Hunger +1 limit, only if it survives the swap back to the sword (UNLIKELY) | 8.0 | 14.0 | 4.7 | 6 | 113,239% | 18,143% | 4,536% |
| Smith of Kitava | max plan + Golem Hunger +1 limit, only if it survives the swap back to the sword (UNLIKELY) | 7.1 | 9.1 | 4.7 | 6 | 93,839% | 18,168% | 4,542% |
| Infiltrator | Oro's-level income: 8 Frenzy every cast | 8.0 | 10.0 | 6.1 | 5 | 75,580% | 15,416% | 4,405% |
| Deadeye | Oro's-level income: 8 Frenzy every cast | 8.0 | 14.0 | 4.7 | 5 | 99,084% | 15,876% | 4,536% |
| Smith of Kitava | Oro's-level income: 8 Frenzy every cast | 8.0 | 10.0 | 4.7 | 5 | 88,099% | 16,365% | 4,676% |

Reading:

- **Sustained damage is a near tie (about 11-13k%/s, within 12%).** Echoing is only about 15-35% of sustained damage,
  because one empowered use comes every 10-13 s. So the Frenzy differences between ascendancies move the total only a
  little. The guessed Eclipse uptime (0.7) moves it about as much: Smith's +60% Glory edge comes entirely from that guess.
- **Burst: Deadeye leads** (54k% vs 35-41k% per empowered use), and 82k% if a hand-cast Mark can sit on the boss
  alongside the Called Shots one.
- **Infiltrator gains least.** 30% faster cooldowns give more empowered uses, but each one is thinner because the Frenzy
  is shared between them. The stored use matters only for burst timing.
- **With Oro's-level Frenzy** (8 every cast) all three rise by about 25-35%, and the order stays the same.
- **Not modelled:** ascendancy defences (Smith's 90 max resistances and 25% physical taken as fire; Infiltrator's Scapegoat
  Shade and Stolen Sight evasion; Deadeye's Tailwind), crit nodes (Stolen Sight, Bullseye), and Sand Scour spending
  more than 1 Frenzy per cycle.

**Recommendation (revised, owner: Smith's defence is largely Oro's-dependent): Deadeye.** Originally: Smith of Kitava as the baseline. Damage is within about 10% of the others, and Smith brings the best
defence, which serves the no-death goal. Switch to Deadeye if Worldcutter is played as a one-shot per phase, or if the
1.0 test shows a hand-cast Mark coexists with Called Shots: then Deadeye leads sustained (+15%) and burst (about 2x).
Infiltrator ranks last for this build.

**With the max-Frenzy plan below,** Deadeye and Smith tie on sustained damage (about 15.9k%/s). Deadeye's burst is
about 20% higher (99k% against 82k%), and Smith keeps the better defence. The choice then comes down to survival
against one-shot burst.

## Reaching max Frenzy (owner: "2.8 frenzies is too low. Let's figure out how to hit max")

Every Frenzy source in the pinned data (tree, supports, skills, uniques, runes, soul cores) was checked against a rare 2H
sword with no Rage and no Parry. Two levers do the work:

1. **More gain events.** Combat Frenzy (Persistent buff, 30 Spirit) gives a Frenzy when you Freeze, Electrocute or Pin,
   with an internal cooldown of 6.1 s at L20, 5.1 s at 20% quality (PoB). Cold damage on the sword gives Freeze. That
   runs alongside Sniper's Mark, which is limited to one Mark at a time.
2. **Doubling each gain.** "Chance when you gain a Frenzy Charge to gain an additional Frenzy Charge" is a single stat,
   so its sources add up: Avidity 50% (Deadeye), **Opiloti's Soul Core of Assault 50% (weapon socket, any class)**,
   Idol of Kraityn 15% (gloves, bonded +1 max Frenzy), Frenetic 10% (tree). Deadeye with Opiloti's reaches 100%, so
   every gain counts twice.

Result (the "max plan" rows): Deadeye reaches the 8-Frenzy cap on every cast, with about 1 charge to spare. Smith gets to
about 7 and Infiltrator to about 6. Without Combat Frenzy, Deadeye drops to about 4. Ruled out: Blood Rage (Rage fights
Darkness), Engage, Frenzied Riposte and Disengage (Parry needs a buckler; Disengage needs a spear), Cull the Weak and
Mist Raven (they cull, which happens at most once per boss), Valako's Roar (needs Lightning hits taken), Resonance
(rotates Frenzy sources into Power).

## 1.0 tests

1. Hand-cast Sniper's Mark while Called Shots has marked the boss: are both kept, or does one replace the other?
2. Expert Planning: do the stored Echoing uses recharge one at a time?
3. How much Frenzy does Sand Scour spend to enter Sand Stance, and how often?
4. Eclipse uptime on a boss with and without Kitavan Imprint.
5. Combat Frenzy on a boss: how often does Worldcutter's cold portion Freeze it, and does freeze buildup slow after
   each Freeze?
6. Additional-charge chance above 100%: is it capped at one extra charge, and does Opiloti's core add to Avidity?
