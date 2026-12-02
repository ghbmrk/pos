from dataclasses import replace

from pos_pipeline import sim_eclipse as E


def test_worldcutter_inside_eclipse_always_best():
    for w in (E.World(), E.World(crit=0.4), E.World(glory_per_dark=0.5), E.World(overflow_counts=False)):
        best = max(((i, o) for i in E.SKILLS for o in E.SKILLS), key=lambda p: E.run(*p, w)["pct_per_s"])
        assert best[0] is E.WORLDCUTTER


def test_faster_hits_outside_raise_uptime():
    w = E.World()
    assert E.run(E.WORLDCUTTER, E.CYCLONE, w)["uptime"] > E.run(E.WORLDCUTTER, E.WORLDCUTTER, w)["uptime"]


def test_glory_in_eclipse_gives_full_uptime():
    assert E.run(E.WORLDCUTTER, E.CYCLONE, E.World(glory_in_eclipse=True))["uptime"] > 0.99


def test_more_crit_more_uptime():
    lo = E.run(E.WORLDCUTTER, E.CYCLONE, E.World(crit=0.4))
    hi = E.run(E.WORLDCUTTER, E.CYCLONE, E.World(crit=1.0))
    assert hi["uptime"] > lo["uptime"] and hi["pct_per_s"] > lo["pct_per_s"]
