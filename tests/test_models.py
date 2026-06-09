from synthetic_dataroom.generators.northstar_dental import build_northstar_dental_dataset


def test_northstar_revenue_totals_are_deterministic():
    dataset = build_northstar_dental_dataset()

    assert dataset.revenue_total(2024) == 22.2
    assert dataset.revenue_total(2025) == 24.8
    assert dataset.revenue_growth_pct(2024, 2025) == 11.7


def test_northstar_contains_benchmark_contradiction():
    dataset = build_northstar_dental_dataset()

    assert dataset.contradictions[0].id == "C-001"
    assert "18.0%" in dataset.contradictions[0].claim
    assert "11.7%" in dataset.contradictions[0].conflicting_evidence
