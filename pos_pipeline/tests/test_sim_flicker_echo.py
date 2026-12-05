from pos_pipeline import sim_flicker_echo as S


def test_strike_and_echo_arithmetic():
    s = S.Setup()
    assert S.flicker_strikes(0, s) == 1.0                       # no charge: no One with the Storm bonus
    assert abs(S.flicker_strikes(7, s) - (1 + 2 * 1.2 * 8)) < 1e-9
    assert abs(S.echo_factor(8) - (1 + 0.5 * (2 + 1.6 * 8))) < 1e-9


def test_echo_beats_baseline_on_boss_and_map():
    boss = S.run(S.Setup(mode="boss"))["dps"]
    boss_base = S.run(S.Setup(mode="boss", echo=False, policy="greedy"))["dps"]
    mp = S.run(S.Setup(mode="map", policy="greedy"))["dps"]
    mp_base = S.run(S.Setup(mode="map", echo=False, policy="greedy"))["dps"]
    assert boss > 2 * boss_base
    assert mp > 2 * mp_base


def test_holding_power_beats_greedy_on_boss():
    hold = S.run(S.Setup(mode="boss", policy="hold"))["dps"]
    greedy = S.run(S.Setup(mode="boss", policy="greedy"))["dps"]
    assert hold > greedy


def test_power_income_matters_on_boss():
    good = S.run(S.Setup(illusion_kill=0.5))["dps"]
    poor = S.run(S.Setup(illusion_kill=0.2))["dps"]
    assert poor < good
