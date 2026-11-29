# Worldcutter one-shot: can one hit kill any boss?

Owner ask (cmsg_01RxGYnd78N9kMbbAJ5pWDhUGX3cnay84CbpKSA6zuEqSk): "Explore max Worldcutter hit theory crafting (goal to
ohko any boss)". Follows [build-sword-single-hit-echo.md](build-sword-single-hit-echo.md). Numbers come from
`python -m pos_pipeline.sim_single_hit` (second table). Everything is an estimate: Worldcutter, Echoing Strikes, Eclipse
and Oro's are 1.0 content that PoB can't run yet.

## Answer

- **Normal pinnacle (Arbiter of Ash, 4.27M life): plausible.** It needs about 4.7k-30k damage per 100% attack damage,
  depending on how many 1.0 unknowns go the right way. A mirror-tier 2H melee build is roughly 10k-30k per 100% (this
  is a judgement, not measured: see "Engine attempt").
- **Uber (about 22M, community figure): only at the ceiling.** It needs about 24k per 100% with every optimistic
  reading (Deadeye, Ambush on every afterimage, stages that multiply, Overchannel, Rage). With the floor readings it
  needs about 150k, which is out of reach.
- **"Any boss" at 1.0: no.** With unknown 1.0 uber life (shown here as 2x, 44M) it needs about 49k per 100%, even at
  the ceiling. The bigger brake is boss phases: a boss that turns immune at a life threshold caps any single hit at
  that phase, however large. That is a fight-script rule, not a damage problem.

Recommendation: aim for a **one-shot per phase on pinnacles**, and for uber, **one hit plus its Ignite** (Oro's always
Ignites a full-life target). Two of the 1.0 tests below decide whether to go further: the afterimage stage copy and the
phase-overflow rule.

## Target

| Boss | Life | Source |
|---|---|---|
| Arbiter of Ash, pinnacle | 4,274,058 (L74), fire res 30%, armour 4,099 | poe2db.tw The_Burning_Monolith, 0.5 (data/benchmarks.yaml) |
| Arbiter of Ash, uber | ~22M | community guides, 0.5 (not on poe2db) |
| 1.0 ubers | unknown | shown as 2x uber Arbiter |

Armour barely matters against a multi-million hit (PoE2 armour reduction falls as the hit grows). Pinnacles have 50%
less curse and exposure effect (PoB `ConfigOptions.lua`), so debuffs count for less here. PoB stands in for uber with
"70% less damage taken". On that model, 4.27M life works out to about 14M effective life, which is between the two
rows.

## The stack on one Worldcutter release

| Layer | Floor | Ceiling | Source / status |
|---|---|---|---|
| Worldcutter at 3 stages (L20, 20% quality) | 2,060% (stages add) | 3,808% (stages multiply) | poe2db tooltip; stacking rule untested |
| Echoing Strikes: hit + 0.5 x afterimages | 10 afterimages, x6 | 14 afterimages (Deadeye Thrilling Chase), x8 | poe2db; Thrilling Chase on the count is assumed |
| Eclipse Ambush (30 Darkness, Grim Bargain) | x1.99 on the main hit only | x1.99 on every afterimage | earlier docs; inheritance untested |
| Overchannel (support) | none | x1.15 | poe2db 1.0 gem text |
| Rage 30 | none | x1.30 | PoB 0.5 (1% more attack damage per Rage); may fight Darkness for the bar |
| **1.0 layers total** | **x7.0** | **x23.8** | |
| Oro's Sacrifice as the sword, 10 flames | x2.2 | x2.2 (x3.4 if a second Oro's stacks) | poe2db "Gain 12% of Damage as Extra Fire Damage per Sacrificial Flame"; but Oro's base is about 0.55x a good rare, so the net gain is about x1.2 (x1.9 with two) |

Required damage per 100% attack damage (weapon x increases x supports x crit), from the calculator:

| case | hit | layers | pinnacle 4.27M | uber ~22M | 1.0 at 44M |
|---|---|---|---|---|---|
| floor: rare sword | 2,060% | x7.0 | 29,650 | 152,762 | 305,525 |
| floor + Oro's at 10 flames | 2,060% | x15.4 | 13,477 | 69,437 | 138,875 |
| ceiling: rare sword | 3,808% | x23.8 | 4,712 | 24,277 | 48,553 |
| ceiling + Oro's at 10 flames | 3,808% | x52.4 | 2,142 | 11,035 | 22,070 |
| ceiling + two Oro's stacking | 3,808% | x80.9 | 1,386 | 7,140 | 14,280 |

For the Oro's rows, compare against about 0.55x the rare figure, because Oro's has the weaker base.

## Brakes and how to break them (PvP framing)

1. **Phase gates** (largest). If damage past a threshold is discarded, one hit can't kill a multi-phase boss. How to
   break it: test whether damage carries past the threshold. If it doesn't, plan one Echoing window per phase. The
   12.8 s cooldown sets the gap between hits, so a two-phase boss dies in about 13 s, not in one hit.
2. **Afterimages copy stage 1 only.** This would remove x5-9 of the hit. No workaround: it is the first test.
3. **Afterimages miss a single boss.** "Additional locations" may be off-target. Worldcutter's long cleave line is the
   best shape for this; the test is on a dummy.
4. **Afterimage count is linear in Frenzy.** Each extra max Frenzy adds 0.5 hit (0.75 with Deadeye), about +6% of the
   burst at F=8. Doubling the burst would need about 24 max Frenzy, and no source of that size is known.
5. **Opening timing.** The empowerment lasts 10 s, and Eclipse and Darkness are spent on the first hit. The hit has to
   land on a boss that is already targetable, so cast Echoing Strikes after the intro ends, not before entering.
6. **Ignite.** Oro's "always Ignite targets that are on Full Life", and the opening hit is always on full life, so the
   fire part of a multi-million hit leaves a large Ignite. That turns "one hit" into "one hit plus a few seconds", which
   may be the practical form of an uber one-shot.

## Engine attempt (why the generic figure is a judgement)

A proxy run (Perfect Strike, 2H mace, mirror tier, maximise AverageHit or TotalDPS) gave no usable number. The
pipeline searches supports and the tree on a seed with no weapon, and a mace-only skill is disabled without a mace, so
both stages scored 0 and allocated nothing ("optimizer allocated NOTHING" flag). This is a pipeline gap for
weapon-locked skills: the support and tree searches need the weapon base placed in the seed before they run. Until it is
fixed, or Worldcutter is in PoB at 1.0, the 10k-30k per 100% range is a judgement.

## 1.0 tests (in order)

1. Afterimages copy Worldcutter's stage count.
2. Phase thresholds: does damage carry past them (Arbiter at 55%)?
3. Afterimages hit a single boss.
4. Afterimages inherit Ambush.
5. Worldcutter's stage rule (add or multiply).
6. Thrilling Chase raises the afterimage count.
7. Uber life on poe2db at the repin (2026-12-12).
