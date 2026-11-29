from dataclasses import replace

from pos_pipeline import sim_single_hit as S


def test_afterimage_count_follows_tooltip():
    assert S.afterimages(S.Case(frenzy=8)) == 10
    assert S.afterimages(S.Case(frenzy=8, deadeye=True)) == 14


def test_burst_is_one_plus_half_per_afterimage():
    assert S.burst(S.Case(frenzy=8)) == 6.0
    assert S.burst(S.Case(frenzy=8, ambush=2.0, ambush_inherit=False)) == 7.0


def test_worldcutter_stage_rules():
    add, _ = S.host_hit(S.Case())
    mul, _ = S.host_hit(S.Case(stage_rule="product"))
    assert round(add / (S.WC_L13 * S.WC_L13_TO_L20), 2) == 5.2
    assert mul > add


def test_cycle_gain_below_burst_and_rises_with_cdr():
    c = S.Case(deadeye=True)
    assert 1 < S.cycle_gain(c) < S.burst(c)
    assert S.cycle_gain(replace(c, cdr=0.5)) > S.cycle_gain(c)


def test_report_renders():
    assert "Worldcutter" in S.report()


def test_one_shot_budget_orders_cases():
    cases = dict(S.one_shot_cases())
    life = S.TARGETS["Arbiter of Ash, pinnacle (4.27M, poe2db 0.5)"]
    floor = S.required_generic(cases["floor: rare sword, Echo F=8, Ambush on main hit only"], life)
    ceil = S.required_generic(cases["ceiling: Deadeye, Ambush inherited, stages multiply, Overchannel, Rage"], life)
    assert ceil < floor
    assert round(S.layer_product(cases["floor: rare sword, Echo F=8, Ambush on main hit only"]), 1) == 7.0
    assert "needed per 100%" in S.one_shot_report()
