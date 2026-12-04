from pos_pipeline import sim_hiltless_final as F


def test_life_budget_halved_strength_and_realistic_range():
    assert 4_000 < F.life_budget(tree_inc=0.6) < F.life_budget(tree_inc=1.2) < 6_000
    assert F.life_budget(strength=350) - F.life_budget(strength=250) == 100 * (1 + 0.8)


def test_persistence_orders_and_afterimage_sustain_threshold():
    reset, _ = F.ratio(6_500.0, "reset on consume")
    tau, _ = F.ratio(6_500.0, "decay tau 4 s")
    none, _ = F.ratio(6_500.0, "no decay, 60 s average")
    assert 3 < reset < tau < 12 < 40 < none
    _, low = F.ratio(6_500.0, "decay tau 4 s", afterimages=4)
    _, ok = F.ratio(6_500.0, "decay tau 4 s", afterimages=6)
    assert low["min_life"] < 0.35 < 0.5 < ok["min_life"]


def test_bleed_like_modes():
    window, _ = F.ratio(6_500.0, "bleed-like, each payment lasts 5 s")
    tau, _ = F.ratio(6_500.0, "decay tau 4 s")
    r20, _ = F.ratio(6_500.0, "bleed-like, refreshed total, 20 s phase")
    r60, _ = F.ratio(6_500.0, "bleed-like, refreshed total, 60 s")
    none, _ = F.ratio(6_500.0, "no decay, 60 s average")
    assert tau < window < 12 < r20 < r60
    assert abs(r60 / none - 1) < 0.02   # refreshed while paying every ~1.8 s = no decay
