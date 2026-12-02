# Eclipse cycle: uptime vs damage during Eclipse

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUYAVTVbiryrAh1HfVfx4Rux): "Sim best uptime vs damage during". Build: Deadeye,
Sand Stance Worldcutter on a rare 2H sword, max-Frenzy plan (14 afterimages), 5 Shades ([ascendancy-worldcutter.md](ascendancy-worldcutter.md)).
Numbers: `python -m pos_pipeline.sim_eclipse` (a 120 s time-step fight that starts with Glory banked). This is tooltip
arithmetic and untested.

**Sourced:** Eclipse "Build Glory by gaining Darkness", needs 100 Glory, makes attacks count as from Stealth, "expending
maximum Darkness" (x1.9 at 30), and pauses Shade duration. It "drains 6 Darkness per second, increasing by 40% each
second" after the first 4 s. Grim Bargain: "Gain 5 Darkness on Critical Hit". Shades copy only Ambushing attacks, so
they don't copy outside Eclipse.
**Assumed:** Eclipse ends when Darkness reaches 0. Afterimage and Shade crits feed Grim Bargain. Empowered Worldcutter
is held for Eclipse.
**Switches (unpublished):** crit chance, Glory per Darkness, whether Glory builds during Eclipse, whether Darkness gained
at a full pool counts for Glory.

## Result

| world | inside Eclipse | outside | uptime | %/s |
|---|---|---|---|---|
| default: crit 70%, 1 Glory per Darkness, no Glory in Eclipse, overflow counts | **Worldcutter** | **Cyclone** | 80% | **16,934%** |
|  | Worldcutter | Worldcutter | 72% | 16,361% |
|  | Cyclone | Worldcutter | 74% | 3,376% |
|  | Cyclone | Cyclone | 81% | 3,361% |
| crit 100% | **Worldcutter** | **Cyclone** | 85% | **17,460%** |
|  | Worldcutter | Worldcutter | 80% | 17,155% |
|  | Cyclone | Cyclone | 87% | 3,550% |
|  | Cyclone | Worldcutter | 80% | 3,529% |
| crit 40% | **Worldcutter** | **Cyclone** | 68% | **13,223%** |
|  | Worldcutter | Worldcutter | 59% | 11,953% |
|  | Cyclone | Worldcutter | 59% | 3,029% |
|  | Cyclone | Cyclone | 68% | 2,888% |
| 0.5 Glory per Darkness | **Worldcutter** | **Cyclone** | 69% | **14,944%** |
|  | Worldcutter | Worldcutter | 58% | 14,257% |
|  | Cyclone | Worldcutter | 61% | 3,090% |
|  | Cyclone | Cyclone | 69% | 2,941% |
| Smith +60% Glory (1.6 per Darkness) | **Worldcutter** | **Cyclone** | 86% | **17,595%** |
|  | Worldcutter | Worldcutter | 80% | 17,144% |
|  | Cyclone | Worldcutter | 82% | 3,578% |
|  | Cyclone | Cyclone | 86% | 3,531% |
| Glory builds during Eclipse | **Worldcutter** | **Worldcutter** | 100% | **19,007%** |
|  | Worldcutter | Cyclone | 100% | 19,007% |
|  | Cyclone | Worldcutter | 100% | 3,991% |
|  | Cyclone | Cyclone | 100% | 3,991% |
| overflow doesn't count (Shroud 1.5 s idle to spend) | **Worldcutter** | **Cyclone** | 66% | **14,523%** |
|  | Worldcutter | Worldcutter | 58% | 13,133% |
|  | Cyclone | Worldcutter | 61% | 2,810% |
|  | Cyclone | Cyclone | 66% | 2,715% |

## Reading

- **Damage during Eclipse beats uptime by a wide margin.** Inside, a hit is worth x6.65 (x1.9 Ambush, x3.5 Shades);
  outside it's worth x1. Worldcutter belongs inside Eclipse in every case. Using Cyclone inside to stretch the window
  loses about 80% of the damage.
- **Outside Eclipse, use the fastest-crit skill.** Cyclone refills 100 Glory in about 3.7 s against Worldcutter's
  5.7 s. Uptime rises from 72% to 80%, and that's worth about 3.5% overall even though Cyclone hits much softer. In
  short: Worldcutter in, Cyclone out.
- **The window is set by the drain, not by income.** The drain grows 40% a second, so doubling in-Eclipse Darkness
  income adds only about 2 s. Windows run about 12.5 s. The levers that matter are the ones that shorten downtime.
- **Crit chance is the biggest uptime lever.** Going from 40% to 100% crit moves the total by about 32% (13.2k to
  17.5k%/s), mostly through uptime.
- **Range across the unknowns:** 13-19k%/s. If Glory builds during Eclipse: 100% uptime, +12%. If Darkness overflow
  doesn't count: -14%, plus about 1.5 s of standing still each refill to re-enter Stealth with Shroud. Smith's +60%
  Glory is worth about +4% here.

**Recommendation:** Worldcutter with Echoing only inside Eclipse; Cyclone (or another fast-hitting skill) between
Eclipses; push crit chance toward 100% (Bullseye, Sniper's Mark, gear) before anything else for uptime; bank Glory before
each boss.

## 1.0 tests

1. Glory per Darkness, and whether Glory builds while Eclipse is active.
2. Does Darkness gained at a full pool still build Glory?
3. Do Shade and afterimage crits trigger Grim Bargain?
4. Does Eclipse end when Darkness reaches 0, or on a timer?
