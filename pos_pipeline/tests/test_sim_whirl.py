from dataclasses import replace

from pos_pipeline import sim_whirl as W


def test_ambush_throw_is_quadratic_in_darkness():
    a = W.throw(W.World(dark_max=100.0), True)[0]
    b = W.throw(W.World(dark_max=200.0), True)[0]
    assert b / a > 2.5      # (20+220)(1+6.6) / (20+110)(1+3.3) = 3.3


def test_default_darkness_loses_to_worldcutter_and_high_darkness_wins():
    assert W.run(W.World(dark_max=30.0))["vs_worldcutter"] < 0.5
    assert W.run(W.World(dark_max=164.0))["vs_worldcutter"] > 2.0


def test_window_grows_only_logarithmically():
    lo = W.run(W.World(dark_max=30.0))["window"]
    hi = W.run(W.World(dark_max=300.0))["window"]
    assert hi - lo < 10


def test_count_clause_is_the_main_gate():
    w = W.World(dark_max=164.0)
    assert W.run(replace(w, count_feeds_knives=False))["pct_s"] < 0.15 * W.run(w)["pct_s"]
