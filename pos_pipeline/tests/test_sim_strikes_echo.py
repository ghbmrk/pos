from dataclasses import replace

from pos_pipeline import sim_strikes_echo as S


def _get(name):
    return next(s for s in S.strikes() if s.name == name)


def test_additive_copies():
    assert S.copies() == 10.5


def test_worldcutter_tops_burst():
    wc = S.burst(_get("Worldcutter"))
    assert all(S.burst(s) <= wc for s in S.strikes())


def test_capped_payoff_does_not_scale_with_afterimages():
    st = replace(_get("Boneshatter"), copied=0.0)
    assert S.burst(st, a=2) == S.burst(st, a=14)


def test_stacking_payoff_scales_with_afterimages():
    st = _get("Shred, Frozen target")
    assert S.burst(st, a=14) > 1.5 * S.burst(st, a=6)


def test_olroth_triples_empowered_window():
    r = S.worldcutter_with_supports(True, False, False, False)
    assert abs(r["burst_window"] / r["burst_one"] - 3) < 1e-9


def test_supports_raise_sustained():
    assert S.worldcutter_with_supports()["sustained"] > S.worldcutter_with_supports(False, False, False, False)["sustained"]


def test_crescendo_raises_shadow_assault():
    assert S.shadow_assault_crescendo_gain(True) > S.shadow_assault_crescendo_gain(False)
