from pos_pipeline import sim_compare as C


def test_infernal_step_strike_count_and_time():
    # 10 flames: 32 strikes; all layers hold -> per-use copies x18 at F=8, 4 Shades
    assert C.echo_factor(C.Layers()) * C.shade_factor(C.Layers()) == 18.0
    assert C.infernal_step(C.Layers()) > C.infernal_step(C.Layers(echo_whole_use=False, shade_product=False))


def test_ranking_all_pass():
    rows = {(e, c): p * w for e, c, p, w in C.rows()}
    ist = rows[("Infernal Step (Oro's)", "all tests pass, 10 flames")]
    ako = rows[("Ako's bells (Martial Artist)", "limit: 10 events/s, full coverage, 4 Shades")]
    sos = rows[("Siege of Sands (Elysium)", "9 mirages, Uhtred x1.8, 4 Shades")]
    ttr = rows[("Tear Through Reality (Benevolence)", "tear ignites (Chaos Incarnate)")]
    assert ist > ako > sos > ttr


def test_report_renders():
    assert "Siege of Sands" in C.report()


def test_squire_tempest_only_is_below_martial_artist():
    assert C.squire_ako(1.0, 4) < C.ako(C.AKO_REALISTIC)
