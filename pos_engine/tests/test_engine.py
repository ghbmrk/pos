"""Engine-layer tests forked from poe2-build-mcp (MIT), engine-only subset."""
from __future__ import annotations

from pathlib import Path

import pytest

from pos_engine.engine import PobEngine
from pos_engine import pob_code
from pos_engine.pob_code import decode_code, encode_code

FIXTURES = Path(__file__).parent / "fixtures"

"""Golden-value tests for the headless calculation engine + import codec.

Values are pinned to the PoB-PoE2 commit in pob/PINNED.md; if you bump the submodule and
these drift, re-verify against the GUI and update them in the same commit.
"""

FIREBALL_DPS = 148.2396  # 1.0 pin 76a451c (0.5 pin 76a451c: 124.833)

FIREBALL_AVG = 177.8875  # 1.0 pin 76a451c (0.5: 149.8)

def _spark_caster(engine):
    engine.new_build()
    engine.set_class("Sorceress", "Stormweaver")
    engine.set_level(90)
    engine.add_item(
        "Rarity: Rare\nW\nDueling Wand\n+5 to Level of all Lightning Spell Skills\n"
        "Adds 1 to 85 Lightning Damage to Spells\n112% increased Spell Damage"
    )


def test_ping(engine):
    assert engine.ping()["pong"] is True


def test_fireball_golden(fireball):
    s = fireball.get_stats(["TotalDPS", "AverageDamage", "Speed"])["stats"]
    assert s["TotalDPS"] == pytest.approx(FIREBALL_DPS, rel=1e-3)
    assert s["AverageDamage"] == pytest.approx(FIREBALL_AVG, rel=1e-3)
    assert s["Speed"] == pytest.approx(0.8333, rel=1e-2)


def test_import_code_roundtrip(fireball):
    xml = fireball.get_xml()
    assert "PathOfBuilding2" in xml
    assert decode_code(encode_code(xml)) == xml


def test_import_reproduces_stats(engine):
    engine.new_build()
    engine.paste_skill("Fireball 20/0  1")
    xml = engine.get_xml()
    engine.new_build()
    res = engine.load_build_xml(xml)
    assert res["mainSkill"] == "Fireball"
    assert res["stats"]["TotalDPS"] == pytest.approx(FIREBALL_DPS, rel=1e-3)


def test_custom_mod_increases_dps(fireball):
    before = fireball.get_stats(["TotalDPS"])["stats"]["TotalDPS"]
    after = fireball.set_config(custom_mods="100% increased Fire Damage")["stats"]["TotalDPS"]
    assert after > before


def test_equip_item_returns_stats(fireball):
    res = fireball.add_item("New Item\nElementalist Robe")
    assert "TotalDPS" in res["stats"]


def test_equip_replaces_slot(fireball):
    craft = "Rarity: Rare\nWand\nAttuned Wand\n{}% increased Cast Speed".format
    fireball.add_item(craft(10))
    s1 = fireball.get_stats(["Speed"])["stats"]["Speed"]
    fireball.add_item(craft(25))  # same slot -> must replace, not be ignored
    s2 = fireball.get_stats(["Speed"])["stats"]["Speed"]
    assert s2 > s1


def test_import_code_fixture(engine):
    # A real build serialized through the actual codec; locks the import + codec + engine path.
    code = (Path(__file__).parent / "fixtures" / "witchhunter_detonate.pobcode").read_text().strip()
    engine.new_build()
    r = engine.load_build_code(code)
    assert r["mainSkill"] == "Detonate Living"
    b = engine.get_build()
    assert b["class"] == "Mercenary" and b["level"] == 90




def test_damage_diagnostic_flags_buff_skill(engine):
    # A reservation/buff skill computes ~0 DPS by design; the diagnostic must say so (not silence).
    engine.new_build()
    engine.set_class("Witch", "Infernalist")
    engine.set_level(90)
    engine.paste_skill("Plague Bearer 20/20  1")
    r = engine.get_stats(["TotalDPS"])
    assert (r["stats"].get("TotalDPS") or 0) == 0
    assert r.get("warning") and "buff/reservation" in r["warning"]


def test_paste_tolerates_missing_count(engine):
    # Supports written without the trailing count must not be silently dropped (#4).
    _spark_caster(engine)
    engine.paste_skill("Spark 20/20  1\nControlled Destruction 20/20\nLightning Penetration 20/20")
    names = [g["name"] for g in engine.get_build()["mainSkillGroup"]]
    assert "Controlled Destruction" in names and "Lightning Penetration" in names


def test_multiprojectile_dps_note(engine):
    # TotalDPS is per-projectile; a multi-projectile skill gets ProjectileCount + a dpsNote (#2).
    _spark_caster(engine)
    r = engine.paste_skill("Spark 20/20  1")
    assert (r["stats"].get("ProjectileCount") or 0) > 1
    assert r.get("dpsNote") and "projectile" in r["dpsNote"].lower()


def test_support_level_does_not_change_dps(engine):
    # PoE2 supports are fixed-effect (don't scale with gem level); level field is cosmetic (#3).
    _spark_caster(engine)
    lvl1 = engine.paste_skill("Spark 20/20  1\nControlled Destruction 1/20  1")["stats"]["TotalDPS"]
    _spark_caster(engine)
    lvl20 = engine.paste_skill("Spark 20/20  1\nControlled Destruction 20/20  1")["stats"][
        "TotalDPS"
    ]
    assert lvl1 == pytest.approx(lvl20, rel=1e-6)


def test_add_skill_group_applies_aura_without_changing_main(engine):
    # A second enabled group (Archmage) must buff the main skill, not replace it (#1).
    _spark_caster(engine)
    engine.paste_skill("Spark 20/20  1\nControlled Destruction 20/20  1")
    engine.set_config(custom_mods="+2000 to maximum Mana")
    before = engine.get_stats(["TotalDPS"])["stats"]["TotalDPS"]
    engine.add_skill_group("Archmage 20/20  1")
    after = engine.get_stats(["TotalDPS"])["stats"]["TotalDPS"]
    assert engine.get_build()["mainSkill"] == "Spark"  # main unchanged
    assert after > before * 1.2  # Archmage's mana-based damage applied


def test_optimize_passives_spends_more_via_small_pass(engine):
    # After the Notables pass plateaus, a second small/travel-node pass spends leftover budget the
    # old single pass stranded (#5). The greedy is deterministic now (stable candidate ordering),
    # so this is stable; remaining points on a gear-less skeleton are legitimately unplaceable.
    _spark_caster(engine)
    engine.paste_skill("Spark 20/20  1\nControlled Destruction 20/20  1")
    r = engine.optimize_passives(metric="balanced", points=0)
    assert r["smallNodePoints"] >= 1  # the small-node pass placed points Notables-only would strand
    assert r["pointsUsed"] >= 60  # a solid majority of the build's worthwhile nodes


def test_optimize_passives_is_deterministic(engine):
    # Stable candidate ordering -> identical allocation across runs (no pairs()-order drift). (#5)
    _spark_caster(engine)
    engine.paste_skill("Spark 20/20  1\nControlled Destruction 20/20  1")
    first = engine.optimize_passives(metric="balanced", points=0)["pointsUsed"]
    _spark_caster(engine)
    engine.paste_skill("Spark 20/20  1\nControlled Destruction 20/20  1")
    second = engine.optimize_passives(metric="balanced", points=0)["pointsUsed"]
    assert first == second


def test_eval_items_batches_and_restores(engine):
    engine.new_build()
    engine.set_class("Sorceress", "Stormweaver")
    engine.set_level(90)
    engine.paste_skill("Spark 20/20  1")
    engine.add_item("Rarity: Rare\nOrig\nDueling Wand\n20% increased Spell Damage", slot="Weapon 1")
    base = engine.get_stats(["TotalDPS"])["stats"]["TotalDPS"]
    cands = [
        "Rarity: Rare\nA\nDueling Wand\n150% increased Spell Damage",
        "Rarity: Rare\nB\nDueling Wand\n+5 to Level of all Lightning Spell Skills",
    ]
    res = engine.eval_items("Weapon 1", cands, keys=["TotalDPS"])["results"]
    assert all(r and r["TotalDPS"] > 0 for r in res)
    # build restored to the original item, not the last candidate
    assert engine.get_stats(["TotalDPS"])["stats"]["TotalDPS"] == pytest.approx(base, rel=1e-6)


def test_optimize_passives_weighted_goals(engine):
    engine.new_build()
    engine.set_class("Sorceress", "Stormweaver")
    engine.set_level(90)
    engine.add_item("Rarity: Rare\nW\nDueling Wand\n100% increased Spell Damage")
    engine.paste_skill("Spark 20/20  1")
    r = engine.optimize_passives(goals={"TotalDPS": 0.5, "Life": 0.5}, points=40)
    assert r["metric"] == "weighted"
    m = r["metrics"]
    assert (
        m["Life"]["final"] >= m["Life"]["start"] and m["TotalDPS"]["final"] > m["TotalDPS"]["start"]
    )


def test_optimize_passives_require_forces_node(engine):
    engine.new_build()
    engine.set_class("Sorceress", "Stormweaver")
    engine.set_level(90)
    engine.paste_skill("Spark 20/20  1")
    r = engine.optimize_passives(metric="TotalDPS", points=20, require=["Eldritch Battery"])
    assert any(a.get("required") and a["name"] == "Eldritch Battery" for a in r["allocated"])
    assert r.get("requiredPoints", 0) > 0




def test_new_build_resets(engine):
    # new_build clears gear/skills so a from-scratch build doesn't inherit a prior one's state.
    engine.new_build()
    engine.set_class("Sorceress", "Stormweaver")
    engine.paste_skill("Spark 20/20  1")
    engine.add_item("Rarity: Rare\nW\nDueling Wand\n100% increased Spell Damage", slot="Weapon 1")
    engine.new_build()
    b = engine.get_build()
    assert not b.get("gear") and not b.get("mainSkill")


def test_boss_tier_sets_enemy_resistance(engine):
    # Setting the boss tier applies that tier's enemy elemental resistance (PoB only sets it as a
    # GUI placeholder otherwise); harder tiers => lower computed DPS for an elemental skill.
    engine.new_build()
    engine.set_class("Sorceress", "Stormweaver")
    engine.set_level(90)
    engine.add_item(
        "Rarity: Rare\nW\nDueling Wand\n+5 to Level of all Lightning Spell Skills\n"
        "Adds 1 to 85 Lightning Damage to Spells\n100% increased Spell Damage"
    )
    engine.paste_skill("Spark 20/20  1")
    r = engine.set_config(options={"enemyIsBoss": "Boss"})
    assert r.get("enemyResist", {}).get("lightning") == 30
    boss = engine.get_stats(["TotalDPS"])["stats"]["TotalDPS"]
    engine.set_config(options={"enemyIsBoss": "Pinnacle"})  # 50% res
    pinn = engine.get_stats(["TotalDPS"])["stats"]["TotalDPS"]
    assert pinn < boss  # a tankier tier computes lower DPS


def test_alloc_passive_warns_over_budget(engine):
    engine.new_build()
    engine.set_class("Sorceress", "Stormweaver")
    engine.set_level(90)
    engine.paste_skill("Spark 20/20  1")
    engine.optimize_passives(metric="balanced", points=0)
    engine.set_level(40)  # filled tree now exceeds the smaller budget
    cand = [
        n
        for n in engine.search_passives(query="", node_type="Notable", limit=300)["results"]
        if not n.get("alloc") and (n.get("pathDist") or 99) <= 2
    ]
    a = engine.alloc_passive(cand[0]["id"])
    assert a.get("warning") and "over budget" in a["warning"]


def test_unmodeled_skill_surfaced(engine):
    # Mana Tempest's empower isn't modeled by PoB; the engine must say so (DPS understated).
    engine.new_build()
    engine.set_class("Sorceress", "Stormweaver")
    engine.set_level(90)
    engine.paste_skill("Spark 20/20  1")
    engine.add_skill_group("Mana Tempest 20/20  1")
    r = engine.get_stats(["TotalDPS"])
    assert r.get("engineNote") and "Mana Tempest" in r["engineNote"]


def test_equip_bad_base_returns_error_not_crash(engine):
    # An unrecognized base must not surface a raw Lua traceback (#7).
    engine.new_build()
    engine.set_class("Ranger", "Deadeye")
    r = engine.add_item(
        "Rarity: Rare\nPhantom String\nNot A Real Bow Base\nAdds 50 to 90 Physical Damage"
    )
    assert r.get("ok") is False and "base" in (r.get("error") or "").lower()


def test_attack_rate_binds_to_weapon(engine):
    # Regression for the friend's frozen-Speed report: a bow attack's Speed responds to +attack
    # speed (the weapon's rate binds to the skill). #1-3 were a broken-weapon downstream effect.
    engine.new_build()
    engine.set_class("Ranger", "Deadeye")
    engine.set_level(90)
    engine.add_item(
        "Rarity: Rare\nB\nFanatic Bow\nAdds 40 to 75 Physical Damage\n38% increased Attack Speed",
        slot="Weapon 1",
    )
    engine.paste_skill("Ice Shot 20/20  1")
    base = engine.get_stats(["Speed"])["stats"]["Speed"]
    fast = engine.set_config(custom_mods="100% increased Attack Speed")["stats"]["Speed"]
    assert base > 0 and fast == pytest.approx(base * 2, rel=0.05)


def test_multiprojectile_note_frames_shotgun_as_per_skill(engine):
    # The dpsNote must NOT claim PoE2 "has no shotgunning" (false — overlap is per-skill) and must
    # NOT tell users to multiply TotalDPS by projectile count. It should frame overlap as per-skill
    # and tell the reader to verify. (#4-5 wrong-advice regression guard.)
    _spark_caster(engine)
    r = engine.paste_skill("Spark 20/20  1")
    note = (r.get("dpsNote") or "").lower()
    assert note  # Spark fires many projectiles -> note present
    assert "multiple of this" not in note  # not the old "effective DPS is a multiple" advice
    assert "no shotgun" not in note  # must NOT claim PoE2 has no shotgunning
    assert "per-skill" in note  # frames overlap/shotgun as per-skill
    assert "verify" in note  # tells the reader to verify, not assume


def test_crit_chance_lever_registers_on_engine(engine):
    # Regression: "increased Critical Hit Chance" (PoE2) must raise crit chance; the PoE1 wording
    # "Critical Strike Chance" is silently ignored by the engine — which had made the crit lever
    # invisible to rank_levers/solve_for and steered builds away from the crit (pinnacle) archetype.
    engine.new_build()
    engine.set_class("Huntress", "Amazon")
    engine.set_level(95)
    engine.paste_skill("Lightning Spear 20/20  1")
    engine.add_item(
        "Rarity: Rare\nX\nGrand Spear\n--------\nAdds 200 to 400 Lightning Damage", slot="Weapon 1"
    )
    base = engine.get_stats(["CritChance"])["stats"]["CritChance"]
    engine.set_config(custom_mods="100% increased Critical Hit Chance")
    raised = engine.get_stats(["CritChance"])["stats"]["CritChance"]
    engine.set_config(custom_mods="100% increased Critical Strike Chance")
    ignored = engine.get_stats(["CritChance"])["stats"]["CritChance"]
    engine.set_config(custom_mods="")
    assert raised > base  # PoE2 wording registers
    assert ignored == base  # PoE1 wording does nothing — documents the rename


def test_optimize_passives_respects_separate_ascendancy_budget(engine):
    # Ascendancy is a SEPARATE 8-point pool: optimize_passives must auto-allocate ascendancy notables
    # WITHOUT charging them to the passive budget (which had stranded passive points) and never exceed
    # 8; get_build reports the pool so over-allocation is visible.
    engine.new_build()
    engine.set_class("Sorceress", "Stormweaver")
    engine.set_level(95)
    engine.paste_skill("Spark 20/20  1")
    engine.add_item(
        "Rarity: Rare\nW\nDueling Wand\n+5 to Level of all Lightning Spell Skills\n"
        "Adds 40 to 600 Lightning Damage to Spells\n117% increased Spell Damage",
        slot="Weapon 1",
    )
    engine.optimize_passives(metric="TotalDPS", points=0)  # use all available passive points
    b = engine.get_build()
    assert b["ascendancyPointsMax"] == 8
    assert 0 < b["ascendancyPointsUsed"] <= 8  # auto-allocated, within the separate cap
    assert b["ascendancyNotables"]  # ascendancy notables were actually allocated
    assert b["pointsUsed"] <= b["pointsAvailable"]  # passive count excludes ascendancy
    assert "ascendancyNote" not in b  # not over budget -> no warning




def test_optimize_passives_require_respects_budget_and_reset(engine):
    # Footgun fix: requiring nodes on an already-full tree must NOT over-allocate into an illegal
    # (>budget) tree — it skips + reports them. reset=True re-plans from scratch so the required
    # nodes (e.g. jewel sockets) fit within budget — the clean way to add sockets to a full tree.
    engine.new_build()
    engine.set_class("Huntress", "Amazon")
    engine.set_level(100)
    engine.paste_skill("Lightning Spear 20/20  1")
    engine.add_item(
        "Rarity: Rare\nW\nGrand Spear\nAdds 50 to 400 Lightning Damage\n"
        "+4 to Level of all Projectile Skills\n90% increased Elemental Damage with Attacks",
        slot="Weapon 1",
    )
    engine.optimize_passives(metric="TotalDPS", points=0)  # full tree

    # require on a FULL tree must skip (not over-allocate) and report what it skipped
    r = engine.optimize_passives(metric="TotalDPS", points=0, require=[2491, 7960, 21984])
    over = engine.get_build()
    assert over["pointsUsed"] <= over["pointsAvailable"]  # NOT over-budget (the footgun)
    assert r.get("requireSkipped")  # unfittable required nodes are surfaced

    # reset=True re-plans the whole tree, fitting the required jewel sockets within budget
    engine.optimize_passives(metric="TotalDPS", points=0, reset=True, require=[21984, 32763])
    after = engine.get_build()
    assert after["pointsUsed"] <= after["pointsAvailable"]
    socks = [s["socket"] for s in engine.call("list_jewel_sockets")["sockets"] if s["allocated"]]
    assert 21984 in socks and 32763 in socks  # the required sockets got allocated


def test_damage_diagnostic_silent_when_computable(engine):
    engine.new_build()
    engine.set_class("Witch", "Infernalist")
    engine.set_level(90)
    engine.paste_skill("Fireball 20/20  1")
    r = engine.get_stats(["TotalDPS"])
    assert (r["stats"].get("TotalDPS") or 0) > 0
    assert not r.get("warning")  # a computable build gets no false positive


def test_get_build_surfaces_unspent_points(engine):
    engine.new_build()
    engine.set_class("Witch", "Infernalist")
    engine.set_level(90)
    b = engine.get_build()
    assert b["pointsAvailable"] == 113  # 89 (level-1) + 24 campaign quest points
    assert b["unspentPoints"] == b["pointsAvailable"] - b["pointsUsed"]
    assert "pointsNote" in b  # a fresh tree flags its many unspent points


def test_set_skill_accepts_inline_separators(engine):
    # The natural " / " (and ",") form must apply EVERY support, not just the first gem (the silent
    # support-drop / "Elemental Storm" corruption bug). Bare support names are tolerated too.
    _spark_caster(engine)
    r = engine.paste_skill("Spark 20/20 1 / Controlled Destruction / Lightning Penetration")
    names = [g["name"] for g in engine.get_build()["mainSkillGroup"]]
    assert r["mainSkill"] == "Spark"
    assert "Controlled Destruction" in names and "Lightning Penetration" in names


def test_set_skill_replaces_main_group(engine):
    # set_skill REPLACES the main group (no pile-up) yet preserves aura groups from add_skill_group.
    _spark_caster(engine)
    engine.paste_skill("Spark 20/20 1")
    engine.add_skill_group("Archmage 20/20 1")
    n_after_aura = engine.get_build()["skillGroupCount"]
    for _ in range(3):
        engine.paste_skill("Spark 20/20 1 / Controlled Destruction")
    b = engine.get_build()
    assert b["skillGroupCount"] == n_after_aura  # repeated calls did not accumulate stale groups
    assert b["mainSkill"] == "Spark"


def test_set_skill_unknown_gem_leaves_build_unchanged(engine):
    # A bogus gem name must not silently corrupt the main skill — roll back + report (#set_skill).
    _spark_caster(engine)
    engine.paste_skill("Spark 20/20 1")
    before = engine.get_stats(["TotalDPS"])["stats"]["TotalDPS"]
    r = engine.paste_skill("Notaskill Foobar 20/20 1")
    assert r.get("ok") is False
    after = engine.get_build()
    assert after["mainSkill"] == "Spark"  # unchanged
    assert engine.get_stats(["TotalDPS"])["stats"]["TotalDPS"] == pytest.approx(before, rel=1e-6)


def test_set_skill_recovers_after_bad_input(engine):
    # The exact failure path from the test session: a bad paste must not wedge set_skill — a
    # subsequent good paste recovers the main skill with all supports.
    _spark_caster(engine)
    engine.paste_skill("Spark 20/20 1")
    engine.paste_skill("Notaskill 20/20 1")  # rejected, build unchanged
    r = engine.paste_skill("Spark 20/20 1 / Controlled Destruction / Lightning Penetration")
    names = [g["name"] for g in engine.get_build()["mainSkillGroup"]]
    assert r["mainSkill"] == "Spark"
    assert "Controlled Destruction" in names and "Lightning Penetration" in names


def test_jewel_sockets_and_equip(engine):
    # list_jewel_sockets enumerates tree sockets; equip_jewel into an ALLOCATED socket applies its
    # mods (mana rises), and auto-pick fails cleanly when nothing is allocated.
    engine.new_build()
    engine.set_class("Sorceress", "Stormweaver")
    engine.set_level(90)
    engine.paste_skill("Spark 20/20  1")
    socks = engine.list_jewel_sockets()["sockets"]
    assert socks and all({"socket", "allocated", "filled"} <= set(s) for s in socks)
    # nothing allocated yet -> auto-pick reports cleanly instead of wasting the jewel
    assert engine.equip_jewel("Rarity: Rare\nTJ\nSapphire\n+50 to maximum Mana")["ok"] is False
    sid = socks[0]["socket"]
    assert engine.call("alloc_passive", node=sid).get("ok")
    mana0 = engine.get_stats(["Mana"])["stats"]["Mana"]
    r = engine.equip_jewel("Rarity: Rare\nTJ\nSapphire\n+50 to maximum Mana", socket=sid)
    assert r["ok"] and not r.get("warning")
    assert engine.get_stats(["Mana"])["stats"]["Mana"] > mana0  # jewel's mana applied


def test_equip_jewel_warns_on_unallocated_socket(engine):
    engine.new_build()
    engine.set_class("Sorceress", "Stormweaver")
    engine.set_level(90)
    engine.paste_skill("Spark 20/20  1")
    sid = engine.list_jewel_sockets()["sockets"][0]["socket"]  # unallocated
    r = engine.equip_jewel("Rarity: Rare\nTJ\nSapphire\n+50 to maximum Mana", socket=sid)
    assert r["ok"] and r.get("warning") and "not allocated" in r["warning"].lower()


def test_add_skill_group_in_full_dps_aggregates(engine):
    # A second DAMAGE skill flagged in_full_dps aggregates into FullDPS (clear+boss); without the
    # flag (auras) it would not. Here a second Spark roughly doubles FullDPS over one skill.
    engine.new_build()
    engine.set_class("Sorceress", "Stormweaver")
    engine.set_level(90)
    engine.add_item(
        "Rarity: Rare\nW\nDueling Wand\nAdds 1 to 85 Lightning Damage to Spells\n"
        "100% increased Spell Damage"
    )
    engine.paste_skill("Spark 20/20  1")
    total = engine.get_stats(["TotalDPS"])["stats"]["TotalDPS"]
    engine.add_skill_group("Spark 20/20  1", include_in_full_dps=True)
    full = engine.get_stats(["FullDPS"])["stats"]["FullDPS"]
    assert full > total * 1.5  # the second damage skill aggregated into FullDPS


def test_set_skill_computes_full_dps(engine):
    # FullDPS is off by default in PoB (only summed for groups flagged "include in Full DPS").
    # set_skill now flags the main group, so FullDPS is computed — equal to TotalDPS for a single
    # skill, and the basis for an apples-to-apples comparison against imported multi-skill builds.
    _spark_caster(engine)
    s = engine.paste_skill("Spark 20/20  1")["stats"]
    assert (s.get("FullDPS") or 0) > 0
    assert s["FullDPS"] == pytest.approx(s["TotalDPS"], rel=1e-2)


def test_rake_bleed_counted_in_hit_ailment_dps(engine):
    # Rake is a bleed skill: one hit is the minor part (p2 eval: hit 1.9 vs bleed 12.1). The metric used for
    # Attack/Spell skills (HitAilmentDPS) must count PoB's own BleedDPS on top of TotalDPS.
    engine.new_build()
    engine.set_class("Huntress", "Amazon")
    engine.set_level(90)
    engine.add_item("Rarity: Rare\nB\nHunting Spear\nAdds 40 to 75 Physical Damage", slot="Weapon 1")
    engine.paste_skill("Rake 20/0  1")
    s = engine.get_stats(["TotalDPS", "BleedDPS", "AilmentDPS", "HitAilmentDPS"])["stats"]
    assert s["BleedDPS"] > s["TotalDPS"] > 0
    assert s["AilmentDPS"] == pytest.approx(s["BleedDPS"])
    assert s["HitAilmentDPS"] == pytest.approx(s["TotalDPS"] + s["BleedDPS"])


def test_hard_rss_guard_kills_an_engine_over_the_cap():
    """The memory guard polls the engine's RSS during a call and kills it past hard_rss_mb (runaway protection)."""
    import threading
    from pos_engine.engine import PobEngineError
    with PobEngine(hard_rss_mb=1.0) as eng:           # any engine exceeds 1 MB
        eng._guard(threading.Event())                  # returns after killing
        eng.proc.wait(timeout=5)
        with pytest.raises(PobEngineError):
            eng.ping()
    with PobEngine() as eng:                           # default cap leaves a normal call alone
        assert eng.ping()


def test_set_config_reports_how_many_custom_mods_parsed(fireball):
    """PoB drops a custom line it cannot parse without a word; the count is how callers tell a true zero from a dropped line (L2)."""
    assert fireball.set_config(custom_mods="10% more Damage")["customMods"]["count"] == 1
    assert fireball.set_config(custom_mods="not a modifier at all")["customMods"]["count"] == 0
    fireball.set_config(custom_mods="")


def test_get_stats_all_returns_every_scalar_output(fireball):
    st = fireball.get_stats("all")["stats"]
    assert len(st) > 200 and st["TotalDPS"] > 0 and "Life" in st


def test_get_passive_parse_reports_parse_status_and_gating_tags(engine):
    from pos_catalogue import Catalogue
    engine.new_build()
    node = Catalogue.load().entries("keystone")[0]["node"]
    info = engine.get_passive(node, parse=True)
    assert info["found"] and info["parse"], info
    assert all({"line", "parsed", "mods"} <= set(ln) for ln in info["parse"])
    assert "parse" not in engine.get_passive(node)       # opt-in: the plain summary is unchanged


def test_recycle_replaces_an_engine_over_the_soft_cap_and_keeps_one_under_it():
    """Long loops of reloads leak ~30-50 MB each; owners call recycle() between jobs so the hard cap never kills a job."""
    from pos_engine.engine import recycle

    with PobEngine() as eng:
        assert eng.rss_mb() and eng.rss_mb() > 1.0
        assert recycle(eng, soft_rss_mb=1e9) is eng
        new = recycle(eng, soft_rss_mb=1.0)
        try:
            assert new is not eng and eng.proc.poll() is not None and new.proc.poll() is None
        finally:
            new.close()


def test_a_reload_loop_with_recycle_stays_under_the_hard_cap():
    """Guard for the diagnose OOM: many loads of a real build on one owned engine never reach the hard cap."""
    import pos_engine.engine as E
    xml = next((Path(__file__).parents[2] / "pos_pipeline" / "tests" / "fixtures").glob("spark_golden_pass1.xml")).read_text(encoding="utf-8")
    eng, peak = PobEngine(hard_rss_mb=900), 0.0
    try:
        for _ in range(40):                       # ~40 x 30-50 MB would pass 900 MB without recycling
            eng = E.recycle(eng, soft_rss_mb=500)
            eng.load_build_xml(xml)
            peak = max(peak, eng.rss_mb() or 0)
    finally:
        eng.close()
    assert peak < 900
