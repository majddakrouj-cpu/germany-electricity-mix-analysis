# Electricity Mix Analysis: Germany vs. 9 European Peers (2000-2025)

An end-to-end data analytics project: raw open data -> ETL (Python) -> star schema (SQL) -> analysis queries (SQL window functions) -> Power BI dashboard.

**Question:** How has Germany's electricity mix changed since 2000, and how does it compare with other European countries?

## Tools
Python (pandas), SQL (SQLite, portable to PostgreSQL/SQL Server), Power BI (DAX, data modelling)

## Data
[Our World in Data - Energy dataset](https://github.com/owid/energy-data) (built on Ember, Energy Institute and other public sources). File: `data/owid-energy-data.csv`.
Scope: Germany, France, Poland, Italy, Spain, Netherlands, Denmark, United Kingdom, Sweden, Austria; 2000-2025. The most recent year may be provisional.

## Project structure
```
etl.py                  # builds energy.db + CSV exports
run_queries.py          # runs all analysis queries
sql/00_schema.sql       # star schema (3 dimensions, 2 facts)
sql/01-05_*.sql         # analysis queries
exports/                # clean CSVs for Power BI
powerbi/POWERBI_GUIDE.md# data model, DAX measures, report layout
images/                 # charts
```

## Data model
`fact_generation` (country x year x source) and `fact_country_year` (country x year) joined to `dim_country`, `dim_year`, `dim_source`.

## How to run
```bash
pip install -r requirements.txt
python etl.py
python run_queries.py
```

## Key findings
1. **Renewables went from 6% to 59% of German generation (2000 -> 2024)**, while fossil fuels fell from 64% to 41%.
2. **Wind + solar overtook coal** in 2020 and have stayed ahead since 2022 (2021 was the exception). In 2024: 216 TWh wind + solar vs. 106 TWh coal.
3. **Carbon intensity fell from 504 to 330 gCO2/kWh (2015 -> 2025)**, with a setback in 2021 (+11%) and 2022 (+6%) when coal use rose.
4. **Renewable share is not the same as clean power (2025):** France has only 26% renewables but 41 gCO2/kWh because of nuclear; Germany has 59% renewables but 330 gCO2/kWh. Poland is the most carbon-intensive (589).
5. **Solar growth:** Germany's solar output grew 2.4x since 2015 (38 -> 90 TWh), slower than most peers, which started from a much lower base (e.g. Netherlands 25.7x).

![Germany mix](images/germany_mix.png)
![Renewables vs carbon](images/renewables_vs_carbon.png)

## Limitations
- Generation data only; it does not include prices, grid constraints or imports/exports in the mix shares.
- "Renewable" includes biofuel; the shares are of domestic generation, not consumption.
- Latest-year figures can be revised by the data providers.

## Power BI dashboard
Interactive dashboard in `Energy_Transition_Dashboard.pbix` (3 pages). Build steps are in `powerbi/POWERBI_GUIDE.md`.

![Page 1](images/dashboard_page1.png)
![Page 2](images/dashboard_page2.png)
![Page 3](images/dashboard_page3.png)
