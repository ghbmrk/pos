# Infiltrator vs Deadeye vs Smith of Kitava: Worldcutter on a rare 2H sword, no Oro's

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUSNLbUUtTVyZDqvEMUCHiGW): "Run infiltrator vs deadeye vs smith". Context: Oro's
price is unknown, so the main plan is Sand Stance Worldcutter on a rare 2H sword under Eclipse with Shades, and Oro's is
the upgrade (cmsg_01RxGYnd78N9kMbbAJ5pWDhUT6q5zXAiRdUedxYpdxyNSY). Rage is ruled out because it fights Darkness for
the bar, so Blood Rage is out. Numbers: `python -m pos_pipeline.sim_ascend`. This is tooltip arithmetic and untested.

**Unit.** % attack damage per second on one target. All three hold the same sword, so the weapon cancels out.
Shades (5: base 3, plus Dissimulation and Deceptive Coin from the main tree) and the product rule for copies are the
same for all three.

**Frenzy without Oro's.** The only source left is Sniper's Mark: 1 Frenzy per crit activation, 6 s cooldown.
- Deadeye's Called Shots applies the Mark "every five seconds". When the Mark is consumed it goes to *another* enemy,
  so on a lone boss it doesn't come back faster (PoB stat descriptions).
- Avidity: 50% chance for an extra charge. Thrilling Chase: 50% chance to double the consumed benefit.
- Sand Scour spends 1 Frenzy per Echoing cycle to enter Sand Stance.

**Correction to earlier replies.** Expert Planning's "+1 Cooldown Use" is treated as a stored use that recharges one at
a time. That gives one more burst, not twice the rate. The earlier "Echoing x2" figures (355k and 430k) doubled the
rate and assumed Oro's-level Frenzy, so they are superseded. The parallel-recharge reading is shown as its own case.

## Result

| ascendancy | case | Frenzy/cast | afterimages | empowered uses/min | burst (one use) | %/s |
|---|---|---|---|---|---|---|
| Infiltrator | Sniper's Mark only (default) | 1.1 | 3.1 | 6.1 | 35,230% | 11,318% |
| Deadeye | Sniper's Mark only (default) | 2.8 | 6.3 | 4.7 | 53,603% | 12,322% |
| Smith of Kitava | Sniper's Mark only (default) | 1.1 | 3.1 | 4.7 | 41,066% | 12,690% |
| Infiltrator | Infiltrator, stored uses recharge in parallel | 0.1 | 2.1 | 12.2 | 28,962% | 11,915% |
| Deadeye | Deadeye, hand-cast Mark also sits on the boss | 6.0 | 11.1 | 4.7 | 81,809% | 14,526% |
| Deadeye | Deadeye, no Sand Stance Frenzy cost | 3.8 | 7.8 | 4.7 | 62,417% | 13,011% |
| Smith of Kitava | Smith, Glory edge removed (Eclipse uptime equal) | 1.1 | 3.1 | 4.7 | 35,230% | 10,887% |
| Infiltrator | Infiltrator, Eclipse uptime already full (Smith's Glory edge worth nothing) | 1.1 | 3.1 | 6.1 | 41,066% | 13,193% |
| Deadeye | Deadeye, Eclipse uptime already full | 2.8 | 6.3 | 4.7 | 62,482% | 14,363% |
| Infiltrator | Oro's-level income: 8 Frenzy every cast | 8.0 | 10.0 | 6.1 | 75,580% | 15,416% |
| Deadeye | Oro's-level income: 8 Frenzy every cast | 8.0 | 14.0 | 4.7 | 99,084% | 15,876% |
| Smith of Kitava | Oro's-level income: 8 Frenzy every cast | 8.0 | 10.0 | 4.7 | 88,099% | 16,365% |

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

**Recommendation:** Smith of Kitava as the baseline. Damage is within about 10% of the others, and Smith brings the best
defence, which serves the no-death goal. Switch to Deadeye if Worldcutter is played as a one-shot per phase, or if the
1.0 test shows a hand-cast Mark coexists with Called Shots: then Deadeye leads sustained (+15%) and burst (about 2x).
Infiltrator ranks last for this build.

## 1.0 tests

1. Hand-cast Sniper's Mark while Called Shots has marked the boss: are both kept, or does one replace the other?
2. Expert Planning: do the stored Echoing uses recharge one at a time?
3. How much Frenzy does Sand Scour spend to enter Sand Stance, and how often?
4. Eclipse uptime on a boss with and without Kitavan Imprint.
