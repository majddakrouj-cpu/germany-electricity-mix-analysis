# Power BI build guide (about 60-90 minutes)

Power BI Desktop is needed to create the `.pbix` file (free, Windows). Build it yourself from these steps, then save it as `Energy_Transition_Dashboard.pbix` and add screenshots to the repo.

## 1. Load the data
Home > Get data > Text/CSV. Load all five files from `exports/`:
`dim_country`, `dim_year`, `dim_source`, `fact_generation`, `fact_country_year`.
(Alternative: load `energy.db` through an SQLite ODBC driver, or recreate the tables in SQL Server/PostgreSQL with `sql/00_schema.sql`.)

## 2. Model (star schema)
Model view, create these one-to-many relationships (single direction, dimension -> fact):
- `dim_country[country_id]` -> `fact_generation[country_id]` and `fact_country_year[country_id]`
- `dim_source[source_id]` -> `fact_generation[source_id]`
- `dim_year[year]` -> `fact_generation[year]` and `fact_country_year[year]`

Set `dim_year[year]` and `fact` year columns to "Don't summarize".

## 3. DAX measures
```DAX
Total Generation TWh = SUM ( fact_generation[twh] )

Renewable TWh =
CALCULATE ( [Total Generation TWh], dim_source[source_group] = "Renewable" )

Renewable Share % = DIVIDE ( [Renewable TWh], [Total Generation TWh] )

Fossil Share % =
DIVIDE (
    CALCULATE ( [Total Generation TWh], dim_source[source_group] = "Fossil" ),
    [Total Generation TWh]
)

Wind + Solar TWh =
CALCULATE ( [Total Generation TWh], dim_source[source] IN { "Wind", "Solar" } )

Coal TWh =
CALCULATE ( [Total Generation TWh], dim_source[source] = "Coal" )

Carbon Intensity gCO2/kWh = AVERAGE ( fact_country_year[carbon_gco2_per_kwh] )

Carbon Intensity YoY % =
VAR y = MAX ( dim_year[year] )
VAR cur  = [Carbon Intensity gCO2/kWh]
VAR prev = CALCULATE ( [Carbon Intensity gCO2/kWh], dim_year[year] = y - 1 )
RETURN DIVIDE ( cur - prev, prev )
```

## 4. Report pages
**Page 1 - Germany overview**
- Cards: Renewable Share %, Carbon Intensity, Total Generation TWh (slicer: year)
- Stacked area chart: year x `Total Generation TWh`, legend `dim_source[source]`, filter country = Germany
- Line chart: `Coal TWh` vs `Wind + Solar TWh` by year

**Page 2 - Country comparison**
- Bar chart: country x `Renewable Share %` (latest year slicer)
- Scatter: x = Renewable Share %, y = Carbon Intensity, details = country (shows that renewable share is not the same as low carbon)
- Table: ranking with conditional formatting

**Page 3 - Insights**
Short text boxes with 3 findings (copy from README) and the data source.

## 5. Publish
Save the `.pbix`, export screenshots to `images/`, add them to the README, and upload to GitHub. (Publishing to Power BI Service requires a work/school account; screenshots are enough for a portfolio.)
