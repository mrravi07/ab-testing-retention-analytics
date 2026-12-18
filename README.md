<div align="center">

# A/B Testing & User Retention Analytics (`checkout_redesign_v1`)

**End-to-end experimentation, funnel diagnostics, and revenue impact analysis across 50,000 users, 227,150 events, and $240.52K in revenue.**

<p>
  <img src="https://img.shields.io/badge/Python-0F172A?style=for-the-badge&logo=python&logoColor=3776AB" alt="Python"/>
  <img src="https://img.shields.io/badge/PostgreSQL-0F172A?style=for-the-badge&logo=postgresql&logoColor=60A5FA" alt="PostgreSQL"/>
  <img src="https://img.shields.io/badge/Power_BI-0F172A?style=for-the-badge&logo=powerbi&logoColor=F2C811" alt="Power BI"/>
  <img src="https://img.shields.io/badge/SciPy_%26_Statsmodels-0F172A?style=for-the-badge&logo=scipy&logoColor=38BDF8" alt="Statistics"/>
</p>

<p>
  <a href="./ab-testing-retention-dashboard.pdf">
    <img src="https://img.shields.io/badge/VIEW_8--PAGE_DASHBOARD_PDF-0284C7?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" alt="Dashboard PDF"/>
  </a>
  <a href="https://mrravi07.vercel.app">
    <img src="https://img.shields.io/badge/LIVE_PORTFOLIO-0F172A?style=for-the-badge&logo=vercel&logoColor=38BDF8" alt="Portfolio"/>
  </a>
</p>

</div>

> **Note:** This project uses synthetically generated e-commerce data for portfolio and analytical demonstration purposes. Results should not be interpreted as a real-world company experiment.

---

## Executive Verdict

The redesigned checkout experience (**Treatment**) outperformed the existing flow (**Control**) with a **statistically significant +19.54% relative lift in conversion rate** (`6.836% → 8.172%`, `p ≈ 1e-8`) and **+$15,599.89 in incremental revenue**, while maintaining a clean **50/50 Sample Ratio Mismatch (SRM)** split across all 50,000 users.

| KPI | Control | Treatment | Total / Lift |
|---|---:|---:|---:|
| **Assigned Users (SRM 50/50)** | 25,000 | 25,000 | **50,000** |
| **Funnel Events** | 113,629 | 113,521 | **227,150** |
| **Completed Orders** | 1,709 | 2,043 | **3,752** (`+334 orders`) |
| **Conversion Rate** | 6.836% | 8.172% | **+1.336 pp (+19.54% lift)** |
| **Total Revenue** | $112,460.08 | $128,059.97 | **$240,520.05** (`+$15,599.89`) |
| **Average Order Value (AOV)** | $65.80 | $62.68 | **$64.10** (`min $6.28 · max $466.24`) |

---

## Visual Analytics & Charts

### 1. Conversion Funnel Breakdown (227,150 Events)

```mermaid
xychart-beta
    title "E-Commerce Conversion Funnel (Events by Stage)"
    x-axis ["Product View", "Add to Cart", "Checkout Started", "Purchase"]
    y-axis "Events (Count)" 0 --> 150000
    bar [143442, 49927, 30029, 3752]
```

- **Product View → Add to Cart:** `34.81%` (`143,442 → 49,927`)
- **Add to Cart → Checkout Started:** `60.15%` (`49,927 → 30,029`)
- **Checkout Started → Purchase:** `12.49%` (`30,029 → 3,752`)
- **Overall View-to-Purchase Conversion:** `2.62%`

---

### 2. Revenue by Country ($K)

```mermaid
xychart-beta
    title "Total Revenue by Country ($K)"
    x-axis ["India", "USA", "UK", "Canada", "Australia"]
    y-axis "Revenue ($K)" 0 --> 130
    bar [120.13, 48.06, 29.20, 22.98, 20.16]
```

| Country | Users (Share) | Control Orders | Treatment Orders | Total Revenue | Avg Order Value |
|---|---:|---:|---:|---:|---:|
| **India** | 24.85K (49.70%) | 853 | **1,001** | **$120.13K** | $64.80 |
| **USA** | 10.09K (20.18%) | 365 | **406** | **$48.06K** | $62.30 |
| **UK** | 6.12K (12.24%) | 196 | **259** | **$29.20K** | $64.20 |
| **Canada** | 4.92K (9.85%) | 155 | **208** | **$22.98K** | $63.30 |
| **Australia** | 4.02K (8.04%) | 140 | **169** | **$20.16K** | $65.20 |

---

### 3. Orders Share by Device & Acquisition Channel Revenue

```mermaid
pie showData
    title Orders Share by Device (3,752 Total Orders)
    "Mobile (65.57%)" : 2460
    "Desktop (26.87%)" : 1008
    "Tablet (7.57%)" : 284
```

```mermaid
xychart-beta
    title "Total Revenue by Acquisition Channel ($K)"
    x-axis ["Organic", "Paid Search", "Social", "Email", "Referral"]
    y-axis "Revenue ($K)" 0 --> 80
    bar [75, 56, 47, 37, 25]
```

- **Mobile Dominance:** Mobile drives **32.63K users** (`65.23%` of events) and **$158K** revenue (Treatment: `$86K` vs. Control: `$72K`). Desktop generates **$63K** and Tablet **$19K** (highest AOV at `$67.50`).
- **Top Segment:** **Mobile + Organic** (`9,916` users, `774` orders, `$49,919.81` revenue, `$64.50` AOV).

---

## Business Problem & Objectives

Observing a higher order count in the Treatment variant is not enough to ship a product change. This workflow rigorously answers:

- **Statistical Validity:** Is the 50/50 randomization intact (SRM check), and is the conversion lift statistically significant (Z-test, p-value, confidence intervals, effect size)?
- **Monetization Trade-off:** Treatment increased order volume (+334 orders) while AOV dipped slightly ($62.68 vs. $65.80)—did net revenue per user still grow?
- **Funnel Bottlenecks:** Where do users drop off across `product_view` → `add_to_cart` → `checkout_started` → `purchase`?
- **Segment Consistency:** Does the lift hold across all 5 countries, 3 device types, and 5 acquisition channels?
- **Long-Term Retention:** Does the new checkout negatively affect weekly cohort retention (tested with Holm-Bonferroni correction)?

---

## 8-Page Power BI Dashboard Suite

> **Full Interactive Report Export:** [Open 8-Page Dashboard PDF](./ab-testing-retention-dashboard.pdf)

| Page | Dashboard View | Key Highlights |
|---|---|---|
| **1** | **Executive Summary** | Top-line KPIs, Control vs. Treatment orders & revenue, overall funnel, daily trend |
| **2** | **A/B Test Head-to-Head** | Direct variant lift by country, device, funnel volume, and Experiment Variant Scorecard |
| **3** | **Conversion Funnel & Drop-Off** | Stage-by-stage breakdown, channel checkout volume, Variant × Stage × Device matrix |
| **4** | **Revenue & Monetization Impact** | Total revenue, AOV, min/max order values ($6.28–$466.24), country/device monetization |
| **5** | **User Acquisition & SRM Balance** | Daily signup & assignment balance check (50/50 split), channel mix, cohort summary |
| **6** | **Geographic Performance** | Country-level lift, revenue split, AOV comparison, and Country × Variant scorecard |
| **7** | **Device & Channel Lab** | Mobile vs. Desktop vs. Tablet behavior, channel ROI, Device × Channel matrix |
| **8** | **Event Telemetry & Order Audit** | Granular event mix share and searchable order-level attribution log (top order: `O0001844`, `$466.24`) |

### Dashboard Previews

| 1. Executive Summary | 2. A/B Test Head-to-Head |
|---|---|
| ![Executive Summary](docs/01_executive_summary.png) | ![Head-to-Head](docs/02_ab_test_head_to_head.png) |
| **3. Funnel & Drop-Off Analysis** | **4. Revenue & Monetization Impact** |
| ![Funnel Analysis](docs/03_conversion_funnel.png) | ![Revenue Impact](docs/04_revenue_monetization.png) |
| **5. User Acquisition & SRM Balance** | **6. Geographic Performance** |
| ![Acquisition SRM](docs/05_user_acquisition_srm.png) | ![Geographic Performance](docs/06_geographic_performance.png) |
| **7. Device & Channel Lab** | **8. Event Telemetry & Order Audit** |
| ![Device Channel Lab](docs/07_device_channel_lab.png) | ![Order Audit](docs/08_event_telemetry_audit.png) |

---

## Project Architecture

```mermaid
flowchart TD
    A[Synthetic Raw Data<br/>Users · Assignments · Events · Orders] --> B[Data Validation<br/>Nulls · Duplicates · Integrity · 50/50 SRM Check]
    B --> C[Exploratory Data Analysis<br/>KPIs · Funnel · Segment Splits]
    C --> D[Statistical A/B Testing<br/>Z-Test · p-Value · CI · Effect Size]
    C --> E[Cohort Retention Analysis<br/>Weekly Cohorts · Holm Correction]
    D --> F[PostgreSQL Analytics Schema<br/>SQL KPI, Funnel, Segment & Cohort Views]
    E --> F
    F --> G[8-Page Power BI Dashboard<br/>Live PostgreSQL Connection]
```

---

## Tech Stack

| Category | Tools |
|---|---|
| **Programming** | Python |
| **Data Manipulation** | Pandas, NumPy |
| **Statistics** | SciPy, Statsmodels |
| **Visualization** | Power BI (8-page report), Matplotlib, Seaborn, Plotly |
| **Database & SQL** | PostgreSQL, SQLAlchemy, psycopg2 |
| **Version Control** | Git & GitHub |

---

## Getting Started

### Prerequisites
- Python 3.9+
- PostgreSQL 14+
- Power BI Desktop (to open `.pbix` files)

### Installation

```bash
git clone [https://github.com/mrravi07/ab-testing-retention-analytics.git](https://github.com/mrravi07/ab-testing-retention-analytics.git)
cd ab-testing-retention-analytics

python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
```

### Environment Variables
Store your local database credentials in `.env` (never commit `.env`; only commit `.env.example`):

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=ab_testing_db
DB_USER=your_postgres_user
DB_PASSWORD=your_postgres_password
```

### Usage
1. Run the Python data generation and validation scripts to build tables and verify the 50/50 SRM balance.
2. Execute the statistical hypothesis testing and weekly cohort retention scripts.
3. Load processed datasets into PostgreSQL and run the SQL analytical views.
4. Open the Power BI report (`.pbix`) and refresh the PostgreSQL connection to explore all 8 pages.

---

## Folder Structure

```text
ab-testing-retention-analytics/
├── data/                                   # Raw and processed datasets
├── src/                                    # Data generation, validation & statistical tests
├── sql/                                    # PostgreSQL schema & analytical queries
├── dashboard/                              # Power BI (.pbix) report
├── docs/                                   # 8 dashboard screenshots (01_*.png to 08_*.png)
├── ab-testing-retention-dashboard.pdf      # Complete 8-page dashboard export
├── .env.example                            # Placeholder environment variables
├── requirements.txt                        # Python dependencies
└── README.md                               # Project documentation
```

---

## License

MIT

## Author

**Ravi Kumar Singh**  
- Portfolio: https://mrravi07.vercel.app  
- LinkedIn: https://www.linkedin.com/in/ravi-kumar-singh-99777a2a6  
- GitHub: https://github.com/mrravi07  
- Fiverr: https://www.fiverr.com/techno_ravi  
- Email: techravirajput@gmail.com
