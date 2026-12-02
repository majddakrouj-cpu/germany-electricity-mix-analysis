-- Star schema for the electricity-mix analysis (SQLite; portable to PostgreSQL/SQL Server)
CREATE TABLE dim_country (
    country_id INTEGER PRIMARY KEY,
    country    TEXT NOT NULL UNIQUE,
    iso_code   TEXT,
    is_focus   INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE dim_year   (year INTEGER PRIMARY KEY);
CREATE TABLE dim_source (
    source_id    INTEGER PRIMARY KEY,
    source       TEXT NOT NULL UNIQUE,
    source_group TEXT NOT NULL            -- Fossil / Renewable / Low-carbon (non-renewable)
);
CREATE TABLE fact_generation (            -- grain: country x year x source
    country_id INTEGER NOT NULL REFERENCES dim_country(country_id),
    year       INTEGER NOT NULL REFERENCES dim_year(year),
    source_id  INTEGER NOT NULL REFERENCES dim_source(source_id),
    twh        REAL NOT NULL,
    PRIMARY KEY (country_id, year, source_id)
);
CREATE TABLE fact_country_year (          -- grain: country x year
    country_id          INTEGER NOT NULL REFERENCES dim_country(country_id),
    year                INTEGER NOT NULL REFERENCES dim_year(year),
    population          REAL,
    gdp                 REAL,
    generation_twh      REAL,
    demand_twh          REAL,
    carbon_gco2_per_kwh REAL,
    net_imports_twh     REAL,
    PRIMARY KEY (country_id, year)
);
CREATE INDEX ix_gen_year ON fact_generation(year);
