# Ako's Answer bells x Shades / afterimages

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUBw2u5FZt72BwnAqvASKngq): "akos answer + afterimages and/or shades doing huge
number of hits on more bells without hitting limit". Numbers: `python -m pos_pipeline.sim_bells` (tooltip arithmetic,
% attack damage per second before generic scaling). All 1.0 content is untested. Builds on F1 in
[adversarial-1-0-scaling.md](adversarial-1-0-scaling.md) and on [afterimages-x-shades.md](afterimages-x-shades.md).

## Verdict

- **Ako's Answer does break the bell's hit limit, but the hit count is not the limit that binds afterwards.** Each
  bell turns hits into shockwaves at most once per 0.1 s (Hollow Focus) or 0.3 s (Tempest Bell). Past 10 hit events
  per second per bell, more hits add nothing.
- **Shades and afterimages land in the same instant as the hit they copy** (assumed; this is test 3), so for shockwaves
  they count as one event. They help by reaching more bells and by adding their own strike damage, which adds to the
  shockwaves rather than multiplying them.
- **The lever that scales is the number of bells x the number of distinct hit events per second** (two multiplicative
  factors, capped at 6 bells x 10 per second). That cap can be reached with attack speed and a multi-hit Strike,
  without copies.
- **Risk that can wipe out the gain:** if a Shade's copy is not a hit "with this weapon", it counts toward the bell's
  limit and pops each Hollow bell on contact. That puts the turret back at its baseline.

| case (sim_bells defaults) | total %/s | vs no Ako's |
|---|---|---|
| No Ako's (Hollow bells pop on 1 hit) | 2,205% | x1.0 |
| Ako's, 3+2 bells | 6,642% | x3.0 |
| Ako's + Overabundance II (6 bells) | 7,791% | x3.5 |
|   hit events at the cap (10/s) | 12,519% | x5.7 |
|   cooldown shared by all bells, not per bell | 2,540% | x1.2 |
| + 3 Shades, copies in the same instant | 10,300% | x4.7 |
| + 3 Shades, copies at a separate instant | 16,258% | x7.4 |
| + 3 Shades whose hits pop bells | 2,882% | x1.3 |

Defaults: Tempest Flurry at 3.5 uses/s x 1.5 hits per use = 5.25 hit events/s, 150% per use, 70% of bells inside your
hit area (90% with Shades round the boss), 1 Tempest Bell drop per second when bells pop. These are estimates; the
shape of the result does not depend on them.

## Sourced text (poe2db, fetched 2026-11-30)

- **Ako's Answer** (Barrier Quarterstaff, 2H): "Strike skills which create Bells are Ancestrally Boosted"; "Skills which
  create Bells have +2 to Limit"; "Bells you create are Immune to Elemental Ailments"; "Hits with this weapon do not
  count towards the number of Hits Bells take to destroy".
- **Hollow Focus** (Martial Artist): "Your Hits immediately destroy the bells, creating a shockwave"; bells are "always
  Primed for Stun, they can be Culled, and Hits against them are always Critical Hits"; at L20 a bell every 2.05 s within
  3 m, limit 3, 21 s duration, shockwave 237%, 2.3 m radius. Hidden stats: "bell shockwave cooldown ms [100]",
  "crushing blow". Its stat block also shows "Tempest Bells are destroyed after an additional 1 Hits". The likely
  reading is that Hollow bells use the same hit counter with a value of 1, which is what Ako's needs (test 1).
  "Modifiers to Cooldown Recovery Rate also apply to bell appearance frequency."
- **Tempest Bell**: limit 3 (L20), 6 s, "Bell is destroyed after 10 Hits", skill cooldown 0.5 s, 4 Combo, shockwave 119%,
  "Shockwave can be triggered once every 0.3 s", hidden "cannot damage bell". The ailment bonus is lost to Ako's
  immunity.
- **Hollow Resonance** (Martial Artist): a bell on your back rings on your crits; cooldown 0.5 s with 3 uses, 187%.
  Crits against Hollow bells keep it at its cap of about 2 per second, which is minor.
- **Martial Master** (Martial Artist): "Skills can build and retain Combo regardless of Weapon Set; Gain Combo from all
  Attack Hits". Martial Adept: +1 Combo per gain. Combo survives the dagger swap, and Tempest Bell's 4 Combo is cheap.
- **Overabundance II**: "+1 to Limit", "40% less Skill Effect Duration". Hollow Focus is a Limit skill and poe2db lists
  this support for it. 21 s x 0.6 = 12.6 s, and 12.6 s / 2.05 s gives 6.1, so all 6 bells stay up.
- **Hollow Form** (Martial Artist): channel to create images that each "perform a Socketed Melee Attack once" within
  6 m; consuming a Power Charge gives +2 images. The images attack at separate moments, so each one is a distinct hit
  event. It is the one copy source that raises the event rate, but you can't Strike while you channel.

## Brakes, and whether they break

| brake | status |
|---|---|
| bell hit counter (Tempest 10, Hollow 1) | **broken by Ako's**, for hits "with this weapon" only |
| bell limit 3 | raised to 6 (Ako's +2, Overabundance II +1); no other source in public text |
| shockwave cooldown 0.1 s / 0.3 s | **holds**. Part of the hidden skill data, and nothing in public text changes it. Unknown whether Cooldown Recovery Rate shortens it (test 4) |
| shockwave hits trigger other bells (a chain) | **holds**: Tempest "cannot damage bell"; Hollow shockwaves are tagged "spectral bell shockwave". Gathering Storm's perfect dash "explodes Tempest Bells", but that is a single designed hit |
| bells must be inside your hit area | coverage. Bells spawn within 3 m of you and shockwaves reach 2.3 m, so stand on the boss. Whirling Assault (360°, +1.4 m) or Shades round the boss raise coverage |
| Eclipse drain accelerates 40% per second | **holds**. See the Darkness side effect below |

## Weapon sets (check first)

Ako's Answer is a 2H quarterstaff, and the second weapon set holds only one of the other two weapons:

- **Shades** need a dagger (Shadow Assault, Shroud, Duplicity and Nightmare all require one). Set 2 = dagger (Golem
  Hunger for +1 Shade). Shades copy any Ambushing melee attack, with no weapon condition, so they copy quarterstaff
  Strikes made under Eclipse.
- **Echoing Strikes** needs a sword to cast. Set 2 = sword leaves no Shades. One empowered Strike every 12.8 s makes a
  burst of simultaneous afterimages, which is about one extra shockwave per bell. **Recommendation: drop Echoing Strikes
  from this build.** It suits the one-shot Worldcutter route (x24 per use), not a sustained turret.

Shades and Echoing on the same Ako's build would need a third weapon set or a non-dagger Shade source. Neither is in the
public 1.0 text, so check the Shadow ascendancies on Dec 4.

## The unintended part that does compound: bells as crit dummies

Every hit against a Hollow bell is a Critical Hit, and with Ako's the bells don't die. Crits have no shockwave cooldown,
so every simultaneous copy counts here:

crits/s = hit events x bells reached x (1 + Shades)

Grim Bargain gives 5 Darkness per crit, so the default with 3 Shades is about 5.25 x 4.2 x 4 x 5 ≈ 440 Darkness/s.
Eclipse ends when drain passes income, and drain is 6 x 1.4^t after 4 s, so a window lasts 4 + log1.4(income / 6) s.
That is about 18 s here, against about 11 s from boss crits alone (same Shades, 40% crit chance). With a fast Glory rebuild (Darkness builds Glory),
uptime is about 91%. Eclipse keeps every attack an Ambush, so Shades copy almost all the time and their timers stay
paused.

The brake (accelerating drain) holds: doubling income adds only about 2 s. But it turns Eclipse from a designed burst
window into a near-permanent state. That is the dev-unplanned piece here, and it is what makes Shades worth carrying on
a turret build.

Other on-crit effects with no cooldown (Darkness, charges on crit) scale the same way. For example, Power Charge on crit
feeds Hollow Form's +2 images per charge. That is self-sustaining if crits per image x chance ≥ 1/3, which needs a
chance-to-gain line that triggers on hits against bells (test 6).

## Recommendation

1. Core: Martial Artist + Ako's Answer + Hollow Focus with Overabundance II, plus Tempest Bell. The main stat is
   **distinct hit events per second, up to 10**: attack speed x hits per use (Tempest Flurry's third use Strikes 3 times;
   Whirling Assault spins over +1 s and reaches 360°). Hollow Form images are the only copies that add events.
2. Shades (dagger set + Eclipse + Grim Bargain) are worth about x1.3 on this core if copies land in the same instant,
   or x2.1 if they land at a separate instant. Add them only once test 2 shows that Shade hits don't pop bells.
3. Drop Echoing Strikes here (weapon set conflict, one burst every 12.8 s).
4. Rank against the sword routes: this is a sustained 8,000-16,000% attack damage per second engine with crushing-blow
   heavy-stun lock. Worldcutter is a one-shot of ~49,000% per use every ~13 s. They do different jobs, and this one
   needs no setup.

## 1.0 tests (in order)

1. **Hollow bells persist with Ako's.** Hit a Hollow bell with Ako's equipped. Does it survive and shockwave again
   after 0.1 s?
2. **Shade hits and the counter.** Under Eclipse with 1 Shade, hit a Tempest Bell 5 times. If it pops after 5 hits
   (Shade hits counted, 10 total), Shade copies are not "with this weapon". Then check whether a Shade hit pops a
   Hollow bell.
3. **Copy timing.** Do Shade portions (and afterimages) land in the same frame as your hit? Count shockwaves per bell
   for one Strike with 3 Shades: 1 means same instant.
4. **Cooldown scope and recovery.** With 2 Hollow bells in one swing, are there 2 shockwaves (per bell) or 1 (shared)?
   Does Cooldown Recovery Rate shorten the 0.1 s?
5. **Grim Bargain on bell crits.** Darkness gained per hit on a bell (5 expected, with no internal cooldown).
6. **Bell crits as "on Critical Hit" for charges.** Do Power Charge on crit lines trigger on hits against bells?
7. **Culling.** Culling Strike must be off, since bells "can be Culled". Check that damage alone doesn't kill bells
   (Ako's protects against the hit count, not against damage).
