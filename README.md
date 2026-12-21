# Checkout redesign · A/B testing and retention

**Would a redesigned checkout bring in more revenue if customers placed smaller orders?** In this simulation, the new checkout converted 334 more buyers across two equal groups of 25,000. The average order fell by $3.12, but revenue per assigned user rose by **$0.62**.

[**View all nine pages (PDF)**](doc/ab-testing-retention-dashboard.pdf) · [**Download Power BI**](https://github.com/mrravi07/ab-testing-retention-analytics/raw/refs/heads/main/dashboard/ab-testing-retention-dashboard.pbix) · [Refresh validation](#postgresql-refresh-validation) · [DAX measures](dashboard/checkout.dax) · [SQL queries](sql) · [Python analysis](src)

[![Power BI overview with conversion lift, monthly orders, device and channel comparisons, and the experiment scorecard](doc/01_executive_summary.png)](doc/ab-testing-retention-dashboard.pdf)

> **Synthetic case study** · 1 November 2025 to 30 June 2026 · 50,000 users · 227,150 events · 3,752 orders
>
> The [simulation](src/data_generation.py) assigns users equally at signup and sets the purchase probability per eligible checkout to 12% for control and 14% for treatment. Each user can place at most one order.

## Decision

**Advance the redesign to rollout review in this scenario.** The conversion increase cleared the project's 0.5 percentage point threshold, and the revenue gain remained positive across the 95% bootstrap interval. Before a real rollout, check profit margins, refunds and repeat purchases. This dataset cannot resolve those questions.

| Outcome | Control | Treatment | Difference |
|---|---:|---:|---:|
| Assigned users | 25,000 | 25,000 | 0 |
| Buyers | 1,709 | 2,043 | +334 |
| **Purchase conversion** | **6.836%** | **8.172%** | **+1.336 pp** |
| Checkout completion | 14.85% | 17.94% | +3.09 pp |
| Average order value | $65.80 | $62.68 | −$3.12 |
| **Revenue per assigned user** | **$4.50** | **$5.12** | **+$0.62** |
| Observed revenue | $112,460.08 | $128,059.97 | +$15,599.89 |

### Where the difference appeared

Slightly fewer treatment users started checkout (11,388 versus 11,510), yet more completed a purchase. The [user funnel](reports/eda/funnel_summary.csv) counts each person once per stage, even if they came back several times. Across both groups, **22,898 people** generated **30,029 checkout starts**.

Conversion uses every assigned user as the denominator. Checkout completion uses only people who started checkout, so it helps diagnose the funnel. The primary experiment result comes from the full assigned population.

### How strong is the evidence?

| Metric | Estimate | Evidence |
|---|---|---|
| Conversion | +19.54% relative lift | Two-sided pooled two-proportion z-test, p = 1.43 × 10⁻⁸. The unpooled 95% interval for absolute lift is +0.874 to +1.798 pp. |
| Revenue per user | +$0.624 | 5,000 user-level bootstrap samples per arm, including non-buyers. The 95% interval is +$0.28 to +$0.96. |
| Weekly retention | Week 4 decreased by 0.32 pp | No difference reached significance at weeks 1, 2, 4, 8 or 12 after Holm correction. The week 4 interval spans −0.91 to +0.27 pp, so some harm remains plausible. |

[Group metrics](reports/ab_testing/group_metrics.csv) · [Statistical results](reports/ab_testing/ab_test_results.csv) · [Retention tests](reports/cohort/retention_significance_results.csv)

## Explore the Power BI report

Open the [PBIX file](dashboard/ab-testing-retention-dashboard.pbix) in Power BI Desktop. The imported snapshot works without a database connection. Try selecting **Mobile** on page 1 to compare conversion within that device group. Use page 3 to inspect checkout completion and page 9 to compare returning users.

The PDF shows the default selection and the visible rows of each table. Use the PBIX for filtering, tooltips and scrolling. The statistical intervals above apply to the full sample. Treat country, device and acquisition channel comparisons as exploratory.

| Pages | What to look for |
|---|---|
| [01 · Overview](doc/01_executive_summary.png) / [02 · Variant comparison](doc/02_ab_test_head_to_head.png) | Conversion lift, order volume and the change in average order value |
| [03 · Purchase funnel](doc/03_conversion_funnel.png) / [04 · Revenue](doc/04_revenue_monetization.png) | People versus repeated events, checkout completion and revenue per user |
| [05 · Acquisition](doc/05_user_acquisition_srm.png) / [06 · Countries](doc/06_geographic_performance.png) | Assignment balance and differences in market size |
| [07 · Devices and channels](doc/07_device_channel_lab.png) / [08 · Order audit](doc/08_event_telemetry_audit.png) | Segment performance and reconciliation of purchases with individual orders |
| [09 · Weekly retention](doc/09_weekly_retention.png) | Return rates and the shrinking number of users with enough follow-up |

[![Weekly retention in Power BI showing the two variants, eligible populations and week 4 by device](doc/09_weekly_retention.png)](doc/09_weekly_retention.png)

**Reading the retention chart** — Week 1 starts on the Monday after signup week. A user is retained if they generate any event in the target week. Only fully observed weeks count. Each rate divides returning users by eligible users across cohorts. Later signups have less time to convert or return.

## PostgreSQL refresh validation

**Passed on 21 December 2026** · Power BI Desktop · PostgreSQL 18 · Import mode

A manual refresh of the [nine-page report](dashboard/ab-testing-retention-dashboard.pbix) loaded **50,000 users**, **50,000 experiment assignments**, **227,150 events** and **3,752 orders** from the local PostgreSQL database. All four tables recorded new refresh timestamps and returned to the `Ready` state.

| Check | Result | What was verified |
|---|---:|---|
| [DAX measures](dashboard/checkout.dax) | 35/35 ready | The model reported no measure errors after refresh. |
| [Scorecards](reports/ab_testing/group_metrics.csv) and [purchase funnel](reports/eda/funnel_summary.csv) | 2/2 variants matched | Control and treatment matched the reference counts, conversion rates and revenue metrics. Total revenue was **$240,520.05**. |
| [Audience segments](data/raw) | 150/150 matched | User counts, orders and revenue agreed across 2 variants × 5 countries × 3 devices × 5 channels. |
| [Weekly retention](reports/cohort/weekly_cohort_retention.csv) | 32/32 matched | Eligible users, returning users and retention rates agreed for both variants across weeks 1–16. |

The test used a working copy of the PBIX and compared the refreshed model with the repository’s CSVs. Scheduled refresh in Power BI Service remains untested.

## Reproduce the results

The [four input CSVs](data/raw) are included. The Python workflow runs independently of PostgreSQL and Power BI. Tested with Python 3.13.

```bash
git clone https://github.com/mrravi07/ab-testing-retention-analytics.git
cd ab-testing-retention-analytics
python -m venv .venv
```

Activate the environment with `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS and Linux. Run the following from the repository root.

```bash
python -m pip install -r requirements.txt
python src/data_validation.py
python src/eda_analysis.py
python src/ab_testing.py
python src/cohort_analysis.py
python src/retention_significance.py
python -m pytest -q
```

The scripts write [exploratory summaries](reports/eda), [experiment results](reports/ab_testing) and [cohort tables and heatmaps](reports/cohort). The [tests](tests/test_checkout.py) independently recalculate the scorecard, funnel and eligible retention populations from the raw data. They also check session ordering and the nine-page report structure.

<details>
<summary><strong>Optional PostgreSQL setup and Power BI refresh</strong></summary>

Create an empty local database named `ab_testing_db`. The scripts use the `postgres` account on `localhost:5432` and prompt for the password. The loader creates the `analytics` schema and skips tables that already contain rows.

```bash
python src/load_postgres.py
python src/run_sql_analysis.py
python src/run_funnel_analysis.py
python src/run_segment_analysis.py
python src/run_cohort_sql.py
```

The [SQL outputs](reports/sql) provide a separate way to check the Python analysis. Power BI imports users, experiment assignments, events and orders from PostgreSQL. To refresh, open **Transform data → Data source settings**, select the PostgreSQL source, confirm your connection and credentials, then choose **Refresh**.

To inspect the calculations, open **DAX Query View** and run [checkout.dax](dashboard/checkout.dax). It contains 35 measures, the five calculated column definitions in comments and a query that returns one row per variant.

</details>

---

**Ravi Kumar Singh** · [Portfolio](https://mrravi07.vercel.app) · [LinkedIn](https://www.linkedin.com/in/ravi-kumar-singh-99777a2a6) · [GitHub](https://github.com/mrravi07) · [Fiverr](https://www.fiverr.com/techno_ravi) · [Email](mailto:techravirajput@gmail.com) · MIT
