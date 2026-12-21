"""Regression checks for the published checkout experiment snapshot."""

import json
from pathlib import Path
from zipfile import ZipFile

import pandas as pd
import pytest

from src.data_validation import check_event_order_consistency

ROOT = Path(__file__).resolve().parents[1]


def csv(path):
    return pd.read_csv(ROOT / path)


@pytest.fixture(scope="module")
def assignments():
    groups = csv("data/raw/experiment_assignments.csv").set_index("user_id")
    assert groups.index.is_unique
    return groups["variant"]


@pytest.fixture(scope="module")
def events():
    return csv("data/raw/events.csv")


def test_scorecard_includes_non_buyers(assignments):
    orders = csv("data/raw/orders.csv").set_index("user_id")
    assert orders.index.is_unique
    assert orders.index.isin(assignments.index).all()
    revenue = orders.revenue.reindex(assignments.index, fill_value=0)
    metrics = csv("reports/ab_testing/group_metrics.csv").set_index("variant")
    assert assignments.value_counts().to_dict() == {"Control": 25000, "Treatment": 25000}
    for arm, values in revenue.groupby(assignments):
        row = metrics.loc[arm]
        assert len(values) == row.users
        assert (values > 0).sum() == row.converters
        assert (values > 0).mean() == pytest.approx(row.conversion_rate)
        assert values.sum() == pytest.approx(row.total_revenue)
        assert values.mean() == pytest.approx(row.revenue_per_user)
    result = csv("reports/ab_testing/ab_test_results.csv").iloc[0]
    control, treatment = metrics.loc[["Control", "Treatment"], "conversion_rate"]
    assert result.absolute_lift_pp == pytest.approx(100 * (treatment - control))
    assert result.relative_lift_pct == pytest.approx(100 * (treatment / control - 1))


def test_funnel_counts_people_once(events, assignments):
    stages = ["product_view", "add_to_cart", "checkout_started", "purchase"]
    funnel = csv("reports/eda/funnel_summary.csv")
    for arm, group in events.groupby(events.user_id.map(assignments)):
        users = group.groupby("event_name").user_id.nunique().loc[stages]
        expected = funnel.loc[funnel.variant == arm]
        assert users.tolist() == expected.users.tolist()
        assert users.iloc[-1] / users.iloc[-2] == pytest.approx(
            expected.conversion_from_previous_stage.iloc[-1]
        )


def test_retention_uses_complete_weeks_and_distinct_users(events, assignments):
    signup = pd.to_datetime(csv("data/raw/users.csv").set_index("user_id").signup_date)
    monday = signup - pd.to_timedelta(signup.dt.weekday, unit="D")
    activity = pd.to_datetime(events.event_timestamp).dt.normalize()
    age = (activity - events.user_id.map(monday)).dt.days // 7
    results = csv("reports/cohort/retention_significance_results.csv")
    assert results.week.tolist() == [1, 2, 4, 8, 12]
    for row in results.itertuples():
        eligible = monday + pd.Timedelta(days=7 * row.week + 6) <= activity.max()
        active = monday.index.isin(events.loc[age == row.week, "user_id"])
        for arm in ["control", "treatment"]:
            group = eligible & assignments.reindex(monday.index).eq(arm.title())
            assert group.sum() == getattr(row, arm + "_users")
            assert (group & active).sum() == getattr(row, arm + "_retained")


def test_session_order_is_checked_within_each_session():
    actions = pd.DataFrame({
        "user_id": ["a", "a", "a"],
        "session_id": ["s1", "s1", "s2"],
        "event_timestamp": [1, 2, 3],
        "event_name": ["product_view", "add_to_cart", "product_view"],
    })
    datasets = {"events.csv": actions, "orders.csv": pd.DataFrame({"user_id": []})}
    assert check_event_order_consistency(datasets) == []
    actions["event_timestamp"] = [2, 1, 3]
    assert check_event_order_consistency(datasets) == [
        "Invalid funnel event sequence in session s1"
    ]


def test_report_pages_and_previews():
    with ZipFile(ROOT / "dashboard/ab-testing-retention-dashboard.pbix") as report:
        assert report.testzip() is None
        prefix = "Report/definition/pages/"
        meta = json.loads(report.read(prefix + "pages.json"))
        pages = meta["pageOrder"]
        assert len(set(pages)) == len(pages) == 9
        assert meta["activePageName"] == pages[0]
        for number, page in enumerate(pages, 1):
            folder = prefix + page + "/"
            definition = json.loads(report.read(folder + "page.json"))
            assert definition["displayName"].startswith(f"{number:02}")
            assert len(list((ROOT / "doc").glob(f"{number:02}_*.png"))) == 1
            visuals = [json.loads(report.read(key)) for key in report.namelist()
                       if key.startswith(folder) and key.endswith("/visual.json")]
            types = [item["visual"]["visualType"] for item in visuals]
            assert types.count("slicer") >= 3
            assert types.count("card") == 5
            assert "tableEx" in types
