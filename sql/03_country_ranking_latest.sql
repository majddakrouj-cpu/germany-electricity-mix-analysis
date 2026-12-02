-- Q3: Ranking of the 10 countries in the latest year: renewable share and carbon intensity
WITH latest AS (SELECT MAX(year) AS y FROM fact_generation),
r AS (
  SELECT c.country,
         100.0 * SUM(CASE WHEN s.source_group = 'Renewable' THEN g.twh END) / SUM(g.twh) AS renewable_pct
  FROM fact_generation g
  JOIN dim_country c USING (country_id)
  JOIN dim_source  s USING (source_id)
  WHERE g.year = (SELECT y FROM latest)
  GROUP BY c.country
)
SELECT RANK() OVER (ORDER BY r.renewable_pct DESC)  AS rank_renewable,
       r.country,
       ROUND(r.renewable_pct, 1)                    AS renewable_pct,
       ROUND(cy.carbon_gco2_per_kwh, 0)             AS gco2_per_kwh,
       RANK() OVER (ORDER BY cy.carbon_gco2_per_kwh) AS rank_cleanest
FROM r
JOIN dim_country c ON c.country = r.country
JOIN fact_country_year cy ON cy.country_id = c.country_id AND cy.year = (SELECT y FROM latest)
ORDER BY rank_renewable;
