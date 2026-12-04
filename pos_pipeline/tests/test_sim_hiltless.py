from dataclasses import replace

from pos_pipeline import sim_hiltless as H


def ratio(w):
    return H.run(w)["sword_units"] / H.run(replace(w, weapon="rare"))["sword_units"]


def test_persistence_orders_the_cases():
    reset = ratio(H.World(mode="reset"))
    tau = ratio(H.World(mode="tau"))
    none = ratio(H.World(mode="none"))
    assert reset < 3 < tau < 20 < none


def test_life_is_near_linear_more_damage():
    lo = H.run(H.World(life=6_000.0))["sword_units"]
    hi = H.run(H.World(life=12_000.0))["sword_units"]
    assert 1.7 < hi / lo < 2.0


def test_leech_cap_bounds_paid_attack_rate():
    # 20% of life per second / 8% per attack = 2.5 paid uses per second, whatever the attack speed
    assert H.run(H.World(inc_as=3.0))["uses_s"] < 2.6


def test_afterimages_that_miss_the_bank_kill_the_dump():
    assert ratio(H.World(mode="reset", bank=True, images_read_bl=False)) < 1.2


def test_two_hiltless_gain_is_small_and_needs_afterimage_leech():
    one = H.run(H.World())["sword_units"]
    two = H.run(H.World(copies=2))["sword_units"]
    assert 1.0 < two / one < 1.5
    assert H.run(H.World(copies=2, afterimages=0))["sword_units"] < 0.2 * two


def test_worldcutter_host_keeps_life_high_and_beats_rare_at_tau_4():
    w = H.World(inc_as=-0.66, skill_pct=2060.0)
    r = H.run(w)
    assert r["min_life"] > 0.85
    assert 2.5 < ratio(w) < 4.0


def test_two_hiltless_pay_off_on_slow_worldcutter_but_need_afterimage_leech():
    w = H.World(inc_as=-0.66, skill_pct=2060.0)
    assert H.run(replace(w, copies=2))["sword_units"] > 3 * H.run(w)["sword_units"]
    assert H.run(replace(w, copies=2, afterimages=0))["uses_s"] < 0.3
