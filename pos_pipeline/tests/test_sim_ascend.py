from dataclasses import replace

from pos_pipeline import sim_ascend as S


def test_deadeye_has_most_afterimages_and_burst():
    d = {a.name: S.dps(a) for a in S.ASCS}
    assert d["Deadeye"]["A"] > d["Infiltrator"]["A"] == d["Smith of Kitava"]["A"]
    assert max(d, key=lambda k: d[k]["burst"]) == "Deadeye"


def test_sustained_spread_is_small():
    vals = [S.dps(a)["total"] for a in S.ASCS]
    assert max(vals) / min(vals) < 1.2


def test_frenzy_capped_and_never_negative():
    assert S.frenzy_per_cast(replace(S.DEADEYE, manual_mark_too=True, sand_frenzy=0, extra=1.0, combat_frenzy=True)) <= S.MAX_FRENZY
    assert S.frenzy_per_cast(replace(S.INFILTRATOR, parallel_recharge=True, sand_frenzy=5)) == 0


def test_report_lists_every_case():
    r = S.report()
    assert r.count("\n") == len(S.cases()) + 1


def test_deadeye_max_plan_reaches_frenzy_cap():
    a = replace(S.DEADEYE, extra=S.AVIDITY + S.OPILOTI, combat_frenzy=True)
    assert S.frenzy_per_cast(a) == S.MAX_FRENZY
    assert S.frenzy_per_cast(replace(a, combat_frenzy=False)) < S.MAX_FRENZY
