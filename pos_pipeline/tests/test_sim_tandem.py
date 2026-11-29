from dataclasses import replace

from pos_pipeline import sim_tandem as T


def test_product_and_sum_readings():
    t = T.Tandem()
    assert T.afterimages(t) == 14
    assert T.portions(t) == 24.0
    assert T.portions(replace(t, shades_get_afterimages=False)) == 10.0
    assert T.portions(replace(t, shades=0)) == 8.0


def test_shade_is_the_better_lever_at_baseline():
    f, s = T.marginal(T.Tandem())
    assert s > f > 1


def test_report_renders():
    assert "Shadow Assault" in T.report()
