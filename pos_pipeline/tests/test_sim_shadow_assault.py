from pos_pipeline import sim_shadow_assault as S


def test_worldcutter_beats_shadow_assault_per_use():
    rows = dict(S.per_use_table())
    wc = rows["Worldcutter, rare 2H sword"]
    assert all(v < wc for k, v in rows.items() if k.startswith("Shadow Assault"))


def test_dash_count_scales_with_afterimages_times_shades():
    on = S.empowered_sa(S.W(), True)["hits"]
    off = S.empowered_sa(S.W(afterimages_order_dashes=False), True)["hits"]
    assert on - off == S.W().shades_dagger * S.W().afterimages


def test_battery_raises_uptime():
    w = S.W()
    assert S.sustained(w, "sa")["uptime"] > S.sustained(w, "wc")["uptime"] + 0.1


def test_battery_wins_when_glory_is_scarce():
    w = S.W(glory_per_dark=0.5)
    assert S.sustained(w, "sa")["units_per_s"] > S.sustained(w, "wc")["units_per_s"]
