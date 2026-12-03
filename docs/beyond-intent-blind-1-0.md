# Blind search: 1.0 interactions beyond dev intent (2026-12-03)

Brief: blind PvP pass against the devs. For each scaling brake, find how to break it.
Assumes additive cloning (1 + 0.5 x afterimages + 0.5 x Shades). Excluded: copies
re-triggering their own skill effects; class headline mechanics working as written;
obvious designed synergies (Whirling Blades x Darkness, Shadow Assault copy recursion).
At most 2 finalists per family. Earlier passes compared only after ranking (last section).

Contamination note: the session start auto-loaded the project memory index, which names
earlier leads. No earlier doc was opened before the ranking below was fixed, and none of the
ranked finalists came from that index.

## Sources

- poe2db 1.0 pages fetched 2026-12-03: Conquerors_of_Wraeclast gems/uniques/items, plus 40
  pages newer than the 2026-11-25 census (`tools/census/new_1_0.json`): Hiltless, Atziri's
  Acuity, Scrap Collector, Nightmare, Cloak of Darkness, Scapegoat, Dart Traps, Deathblow,
  Guillotine, Honourbound Blade, Arcane Parry, Ancestral Crescendo, Rain of Steel, the four
  Standards, Liberator's Chariot, Summon Squire, Bloodvials/Forgemarks, Blueflame Bracers,
  Apron of Emiran, Beetlebite, Keelhaul, Thunderstep, The Fallen Formation, Redblade Banner,
  Uhtred's Constellation, Cluster Grenade, keyword pages (Stealth, Shade, Guard, Blood Loss,
  Valour, Corrupted Blood, Ancestral Boost, Aggravated Bleeding).
- poe2db Version_1.0.0 page: Jonathan Rogers interview digest dated 2026-12-03 (dev statements).
- Old-engine rules: `data/catalogue/601768b.json` (0.5 PoB export).
- Assassin and Infiltrator nodes are still DNT placeholders on poe2db; only "Killstreak",
  "Reaper's Touch", Dart Traps and Scapegoat are named. Bloodmark mod pools are not public.

Dev statements that set brakes (Version_1.0.0 digest): Stealth cooldown resets on kill; traps
regain one cooldown use on entering Stealth; only one gas cloud per monster ("stacking clouds is
gone"); necrotic poison stacks infinitely; bleed has to come from bleed skills; crit capped near
60%; Squire "risky, fixed in 1.1 if it breaks"; Bloodvial trigger mods "some ridiculously
powerful".

## Brake inventory by family

| Family | Brake (dev's limiter) | Break attempt | Verdict |
|---|---|---|---|
| Ailment: Blood Loss | Blood Loss is an enemy-side counter consumed by payoffs | Hiltless puts Blood Loss on *you* from 8% max-life self-damage per attack and pays 4-8 added phys per 10 of it | **Finalist 1** |
| Trap/grenade + remnant | Grenade and trap cooldowns (Cluster Grenade 10 s) | Scrap Collector Ordnance bypasses cooldowns; Cluster Grenade's 18 mini grenades may each count as a detonation, so Ordnance gain per throw > 1 | **Finalist 2** |
| Shade | Shade limit 3, 6 s duration; Nightmare demons stop copying | Demons may leave the limit; Eclipse pauses Shade durations; Nightmare refills from Shade creation (13 Glory each) | **Finalist 3** |
| Defence | Guard needs a source per event | Eclipse: every attack "counts as expending maximum Darkness"; Cloak of Darkness: 10 Guard per Darkness consumed | **Finalist 4** |
| Impale | Impales need hits; extraction needs hits | Ethereal Knives from Stealth (always, under Eclipse) inflict Spectral Impales without hitting; Blade Vortex extracts all impales in a radius into blades | Finalist 5 (low p) |
| Poison | One gas cloud per monster | Pestilent Volley cloud spreads the *largest* poison; if necrotic poison is one aggregated stack and the spread re-applies to the source, stacks double per cloud | Watch item (p ~0.05) |
| Curse / banner | Curse limit | Ezomyte Standard applies all socketed curses from the banner and its aura | Bounded (x1.3-1.8), Knight only |
| Resource: Valour | Strikes consume 5 Valour per Wave | Honourbound "counts as having maximum Valour" | Bounded, Knight only |
| Element | Cold and fire payoffs need separate hits | Blueflame Bracers: cold hits also build Flammability and Ignite, so one hit arms both Concussive Trap payoffs | Bounded |
| Minion | Reviving companion downtime | Siegebreaker -1.5 s revive per Bunkerbuster (3 uses / 4 s) keeps Squire or Magus "Revived Recently" (From the Icy Brink) | Bounded, weak |
| Cooldown diversity | Uhtred's Constellation: 50% less cooldown recovery | Ordnance ignores cooldown recovery, so the penalty is void and the 8% more per different cooldown skill stays | Folded into Finalist 2 |
| Crafting | Bloodmark trigger mods | Not public | Watch item for the Dec 7 patch notes |

Not ranked as beyond intent: Redblade Banner double Power (as designed on its face), Squire
"20% more per different skill" and Demon Magus "15% more per socketed skill" (headline, as
written), Detonate from Stealth (headline: dev-stated trap order combos), Apron of Emiran
aggravated bleed (as written).

## Ranked finalists

Scores: ceiling if the gate holds, p = subjective chance the gate holds, EV = rough expected
multiplier on a comparable build without the interaction. Hand calculations; no sim yet.

### 1. Hiltless self-Blood-Loss accumulator (ailment / resource)

Text (poe2db, Hiltless, 2H sword, req level 27): "You are Blood-Soaked. Skills that consume
Blood-Soaked deal 4 to 8 Added Physical Damage per 10 Blood Loss you have. Take Physical Damage
equal to 8% of your maximum Life when you use an Attack. Physical damage taken this way causes
Blood Loss." Blood Loss keyword: "All Physical damage over time taken by a target is
accumulated as Blood Loss." No decay is stated.

Brake: Blood Loss was built as an enemy-side resource that payoffs consume. Hiltless makes the
player a Blood Loss host, and "You are Blood-Soaked" is permanent, so the consumer never runs
out.

Scalar: BL = 0.08 x L x (attacks between resets). Added phys per hit = 0.6 x BL.
- Example L = 6,000, 2 attacks/s: +480 BL per attack, +288 added phys per hit per attack.
- Reset every attack (consumer clears BL): +288 per hit, about x2 flat damage.
- Decay with a 4 s time constant: BL ~3,840, +2,300 per hit, about x8 flat.
- No decay, 30 s fight: BL ~28,800, +17,300 per hit, about x58 flat.

Buckets on the one scalar: maximum life (linear), attack speed (twice: faster growth and more
hits, so DPS ~ APS^2 x L x tau), persistence tau, then every physical multiplier on the added
damage. It also stacks with additive cloning: copy portions use the same added damage, so the
(1 + 0.5A + 0.5S) factor sits on top.

Cost and its counter: 8% life per attack is 16% life/s at 2 APS. Atziri's Acuity (gloves, no
slot conflict) grants Vaal Pact and "Leech 10% of Physical Attack Damage as Life"; at +2,300
added per hit with ~x3 increased phys, leech per hit (~700) exceeds the 480 cost. Its "10% of
Physical damage dealt by your Hits causes Blood Loss" also feeds enemy Blood Loss for
Rending Dash (70% of it as life loss), a small extra.

Gate (in game): attack a dummy 10 times with Hiltless, read your Blood Loss; wait 5 s, read it
again; use the skill that consumes Blood-Soaked and read it a third time. Unknown: which skills
consume Blood-Soaked (none named in public text).

Ceiling x50+; p(accumulates for 4 s or longer) ~0.3, p(per-use only) ~0.5, p(no usable consumer)
~0.2. EV ~x3.6.

### 2. Scrap Collector x Cluster Grenade ordnance loop (trap / grenade / remnant)

Text: Scrap Collector (Spirit 30): "58% Surpassing Chance to spawn a Scrap Part Remnant when one
of your Grenades or Traps Detonates. Gain an Ordnance after collecting 4 Scrap Parts. Ordnance
can be used to bypass the cooldown of Grenade and Trap Skills. Maximum 3 Ordnance." Cluster
Grenade (crossbow): 10 s cooldown, "throwing out a ring of mini Grenades", "exactly 18 Mini
Grenades" (0.3.0 notes).

Brake: grenade cooldowns are the crossbow grenade limiter. Scrap Collector was written as
"extra uses"; a gain above 1 per throw removes the cooldown outright.

Loop gain per Cluster Grenade throw: g = (1 + 18) x 0.58 x c / 4 = 2.75c, where c is the share
of scraps collected within their 8 s life. The loop closes at c >= 0.36 (0.26 with Abundant
Remnants I and Remnant Attraction). Remnant range: Magnetic/Harmonic Remnants supports,
Remnant Attraction (+50% range, +10% extra). Stormweaver's "Remnants you create reappear once"
would double scraps (any class can equip a crossbow, so this is legal).

Value: Cluster Grenade goes from 1 per 10 s to attack-rate limited (~1.2 uses/s), x12 on that
skill. Spare Ordnance (up to 1.75 per throw) also unlocks Explosive and other grenades. Attack
speed, previously a dead bucket for cooldown skills, becomes live. Uhtred's Constellation on the
grenades: its 50% less cooldown recovery no longer matters, and 8% more per different cooldown
skill used in 8 s gives about x1.4-1.5 with six grenade and utility cooldown skills (Solus
Ipse allows two more copies). Build-level estimate x6-12.

Gate (in game): fire one Cluster Grenade at a dummy with Scrap Collector active and count Scrap
Remnants: about 1 means only the primary counts (dead), about 11 means the loop closes. Patch
notes may also say. Practical cost: collecting scraps means standing where grenades land.

Ceiling x12; p ~0.45. EV ~x3-5. Highest-probability true brake break in this pass.

### 3. Nightmare demon swarm under Eclipse (Shade; the owner's "Shade-own attacks" lead)

Text: Nightmare: "Generate 13 Glory for each Shade you create. Requires 100 Glory. Create a new
Shade, then transform all of your Shades into invulnerable creatures of nightmare... act on
their own and no longer copy your Skills... Demon Shade duration is 20 seconds." Shade keyword:
"The damage penalty only applies to Skills you are also performing" and "Any damage dealt is
dealt by you". Eclipse: "Shades' durations are paused".

Brake: Shade limit 3 and duration. Break: if demons stop counting toward the limit, each
Nightmare adds up to 4 demons and the limit refills for the next 8 Shade creations; if Eclipse's
pause also covers demon duration, demons accumulate for the whole Eclipse.

Count: N ~ 4 x (20 s + T_eclipse) / T_cycle. One Shade creation per second (Shadow Assault
Final Strike, Scapegoat, Shroud) gives T_cycle ~8 s; T_eclipse ~10 s; N ~15. Demon attacks
carry no 50% penalty and are dealt by you. With each demon at 0.25-0.5 of your own hit DPS:
x4.75-8.5. If demons do count toward the limit, N <= 4 and they displace normal Shade copies:
about x1-1.5. Demons are also invulnerable decoys that enemies treat as you.

Gate (in game): with 3 Shades, use Nightmare, then create 3 new Shades and count bodies (4 means
the limit holds; 7 means escape). Then repeat under Eclipse and check demon timers stop.

Ceiling ~x8; p ~0.3. EV ~x2-3. Not copy recursion: demons do not copy skills.

### 4. Eclipse "counts as expending" x Cloak of Darkness Guard (defence)

Text: Eclipse: "Attacks count as being used from Stealth and expending maximum Darkness".
Cloak of Darkness (Spirit 60): "any Darkness that you consume will be converted into Guard. Gain
10 Guard per Darkness consumed. Guard duration is 4 seconds." Grim Bargain: "count as consuming
10% increased amount of Darkness". Guard keyword: single buff, higher kept, cap 200% of life.

Break: if "counts as expending" counts as consuming, every attack refreshes 11 x D_max Guard
without spending anything. D_max 30 gives 330 Guard per attack (weak); the value needs a large
Darkness pool (D_max ~270 for 50% of 6,000 life). Eclipse's own drain may also count as
consumption.

Gate: one attack under Eclipse, read Guard. p ~0.35. Survival lever, not DPS.

### 5. Spectral Impales into Blade Vortex (impale)

Ethereal Knives "from Stealth" (always true under Eclipse) inflict Spectral Impales without
hitting; Blade Vortex extracts Impales in a large radius into orbiting blades. Unknown: whether
Spectral Impales are extractable, and whether blade count has a cap. p ~0.15; value unknown.

### Watch items

- Necrotic poison self-spread: Pestilent Volley's cloud spreads "the largest active Poison". If
  necrotic poison is one aggregated instance and the spread re-applies to the source, stacks
  double per cloud. Needs the necrotic text (not public). p ~0.05, exponential if true.
- Bloodmark trigger mods (Bloodvials of Eldra/Komaki/Rithva): pools not public; Rogers says
  "some can be ridiculously powerful". Read the Dec 7 notes.
- Assassin "Killstreak" and "Reaper's Touch" (Deathblow: 1 Reaper's Touch per Power of slain
  rare/unique): effect text not public.

## Combined picture

The three DPS finalists sit on different weapon classes (2H sword, crossbow, dagger) and do not
combine. Finalist 1 is the only one with an unbounded scalar and the only one that multiplies
with additive cloning (2H sword Strikes with Echoing afterimages and Shades). Finalist 2 is the
most likely to work and converts a cooldown limit into an attack-speed limit.

## Comparison with earlier passes (after ranking)

Grep of `docs/` for each finalist's key terms:

| Finalist | Earlier mention | Status |
|---|---|---|
| 1 Hiltless self-Blood-Loss | none; earlier Blood Loss work is enemy-side only (Rending Dash, `adversarial-1-0-scaling.md` F10) | **new** |
| 2 Scrap Collector x Cluster Grenade | none (Scrap Collector, Ordnance, Cluster Grenade absent) | **new** |
| 2 (part) Uhtred's penalty voided by Ordnance | Uhtred's cooldown flood seen (`adversarial-1-0-scaling.md` F7) | seen; the Ordnance pairing is new |
| 3 Nightmare demon swarm | Nightmare noted as a weak Glory source (`off-intent-scaling-1-0.md`) | **new angle** (limit escape + Eclipse pause) |
| 4 Eclipse x Cloak of Darkness | open test 6 in `build-additive-first-principles.md` | seen |
| 5 Spectral Impales into Blade Vortex | none | new, low p |
| Watch: necrotic self-spread | none | new |
| Bounded: Ezomyte Standard, Honourbound | listed in `theorycraft-squire.md` | seen |

Two of the top three are new and come from 1.0 pages that post-date the 2026-11-25 census
(Hiltless, Scrap Collector, Nightmare's 13 Glory and 20 s numbers). Recommendation: add these
names to `tools/census/new_1_0.json` at the next census rerun, and put the four gate tests on the
1.0 launch checklist next to the Dec 7 patch-notes read.
