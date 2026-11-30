from pos_pipeline import sim_strikes as S


def test_no_strike_reaches_the_hollow_cap():
    assert all(S.score(s)["events"] < 10 for s in S.strikes())


def test_report_ranks_all_four():
    r = S.report()
    for name in ("Tempest Flurry", "Ice Strike", "Whirling Assault", "Staggering Palm"):
        assert name in r


def test_infernal_step_tops_sword_strikes():
    from pos_pipeline.sim_compare import Layers, infernal_step
    best = max(S.sword_score(s) for s in S.sword_strikes())
    assert infernal_step(Layers()) > best
    assert max(S.sword_strikes(), key=S.sword_score).name == "Worldcutter"


def test_unlocked_strikes_below_oro_skills():
    refs = dict(S.oro_reference())
    best = max(S.any_score(s) for s in S.any_strikes())
    assert best < min(refs.values())
    assert max(S.any_strikes(), key=S.any_score).name == "Perfect Strike"
