"""ETL: OWID energy dataset -> SQLite star schema + CSV exports for Power BI.
Source: https://github.com/owid/energy-data (raw CSV in data/)
"""
import sqlite3, pandas as pd, pathlib

ROOT = pathlib.Path(__file__).parent
PEERS = ["Germany","France","Poland","Italy","Spain","Netherlands",
         "Denmark","United Kingdom","Sweden","Austria"]
SOURCES = {  # source -> (column in raw file, group)
    "Coal":("coal_electricity","Fossil"), "Gas":("gas_electricity","Fossil"),
    "Oil":("oil_electricity","Fossil"), "Nuclear":("nuclear_electricity","Low-carbon (non-renewable)"),
    "Wind":("wind_electricity","Renewable"), "Solar":("solar_electricity","Renewable"),
    "Hydro":("hydro_electricity","Renewable"), "Biofuel":("biofuel_electricity","Renewable"),
}

raw = pd.read_csv(ROOT/"data/owid-energy-data.csv")
raw = raw[raw.country.isin(PEERS) & (raw.year >= 2000)].copy()

# --- dimensions
dim_country = (raw[["country","iso_code"]].drop_duplicates().sort_values("country")
               .reset_index(drop=True))
dim_country.insert(0,"country_id",dim_country.index+1)
dim_country["is_focus"] = (dim_country.country=="Germany").astype(int)
dim_year = pd.DataFrame({"year":sorted(raw.year.unique())})
dim_source = pd.DataFrame([(i+1,s,g) for i,(s,(c,g)) in enumerate(SOURCES.items())],
                          columns=["source_id","source","source_group"])

# --- facts
cid = dim_country.set_index("country").country_id
sid = dim_source.set_index("source").source_id
rows=[]
for s,(col,_) in SOURCES.items():
    t = raw[["country","year",col]].rename(columns={col:"twh"})
    t["source_id"]=sid[s]; rows.append(t)
fact_gen = pd.concat(rows)
fact_gen["country_id"]=fact_gen.country.map(cid)
fact_gen["twh"]=fact_gen.twh.fillna(0).round(3)
fact_gen = fact_gen[["country_id","year","source_id","twh"]]

fact_cy = raw[["country","year","population","gdp","electricity_generation",
               "electricity_demand","carbon_intensity_elec","net_elec_imports"]].copy()
fact_cy["country_id"]=fact_cy.country.map(cid)
fact_cy = fact_cy.drop(columns="country").rename(columns={
    "electricity_generation":"generation_twh","electricity_demand":"demand_twh",
    "carbon_intensity_elec":"carbon_gco2_per_kwh","net_elec_imports":"net_imports_twh"})
fact_cy = fact_cy[["country_id","year","population","gdp","generation_twh",
                   "demand_twh","carbon_gco2_per_kwh","net_imports_twh"]]

# --- load into SQLite using schema file
db = ROOT/"energy.db"; db.unlink(missing_ok=True)
con = sqlite3.connect(db)
con.executescript((ROOT/"sql/00_schema.sql").read_text())
for name,df in [("dim_country",dim_country),("dim_year",dim_year),("dim_source",dim_source),
                ("fact_generation",fact_gen),("fact_country_year",fact_cy)]:
    df.to_sql(name,con,if_exists="append",index=False)
    df.to_csv(ROOT/f"exports/{name}.csv",index=False)
con.commit(); con.close()
print("OK:", len(fact_gen),"generation rows,",len(fact_cy),"country-year rows")
