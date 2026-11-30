from dataclasses import replace

from pos_pipeline import sim_bells as B


def test_bell_counts():
    assert B.bells(B.Turret()) == (6, 6)                       # 3 + 2 Ako + 1 Overabundance II; 12.6 s / 2.05 s > 6
    assert B.bells(B.Turret(overabundance=False)) == (5, 5)


def test_cooldown_caps_events():
    t = B.Turret(events=10)
    assert B.shockwaves(replace(t, events=40)) == B.shockwaves(t)


def test_simultaneous_copies_add_no_shockwaves_beyond_coverage():
    base = B.Turret(shades=3)
    h_sim, _ = B.shockwaves(base)
    h_dis, _ = B.shockwaves(replace(base, copies_distinct=True))
    assert h_dis > h_sim


def test_popping_copies_kill_the_turret():
    t = B.Turret(shades=3)
    assert B.dps(replace(t, copies_pop_bells=True))["total"] < B.dps(B.Turret())["total"]


def test_report_renders():
    assert "Hollow" in B.report()
