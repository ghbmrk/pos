"""Checks for the Hiltless recovery-throughput sim (docs/build-hiltless-best.md)."""
from dataclasses import replace

from pos_pipeline import sim_hiltless_pool as m

ES = dict(es=8_000.0, recharge="es", inc_recharge=2.0, faster_start=1.5, pause_below=0.10)


def units(b: m.Build) -> float:
    return m.run(b)["units"]


def test_vaal_pact_is_a_brake_under_the_keyword_leech():
    assert units(replace(m.REF, leech="keyword")) < 0.4 * units(m.REF)


def test_energy_shield_pays_and_life_stays_full():
    b = m.Build(life=6_500.0, copies=2, afterimages=12, skill_pct=2060.0, inc_as=-0.32, **ES)
    r = m.run(b)
    assert r["min_life"] > 0.9
    assert r["units"] > 2 * units(m.REF)


def test_speed_is_quadratic_until_recovery_binds():
    slow = m.Build(life=6_500.0, copies=2, skill_pct=2060.0, inc_as=-0.66, **ES)
    fast = replace(slow, inc_as=-0.32)
    assert units(fast) > 2.4 * units(slow)


def test_two_copies_beat_one_when_recovery_is_not_binding():
    b = m.Build(life=6_500.0, copies=2, skill_pct=2060.0, inc_as=-0.32, **ES)
    assert units(b) > 3 * units(replace(b, copies=1))
