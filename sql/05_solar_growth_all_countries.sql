-- Q5: Solar generation growth 2015 -> latest year per country (multiple of 2015 output)
WITH latest AS (SELECT MAX(year) AS y FROM fact_generation),
solar AS (
  SELECT c.country, g.year, g.twh
  FROM fact_generation g
  JOIN dim_country c USING (country_id)
  JOIN dim_source  s USING (source_id)
  WHERE s.source = 'Solar'
)
SELECT a.country,
       ROUND(a.twh, 1)  AS solar_2015_twh,
       ROUND(b.twh, 1)  AS solar_latest_twh,
       ROUND(b.twh / NULLIF(a.twh, 0), 1) AS growth_multiple
FROM solar a
JOIN solar b ON a.country = b.country
WHERE a.year = 2015 AND b.year = (SELECT y FROM latest)
ORDER BY growth_multiple DESC;
