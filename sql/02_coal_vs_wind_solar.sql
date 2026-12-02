-- Q2: Germany - coal vs wind+solar generation (TWh) and the year wind+solar overtook coal
WITH x AS (
  SELECT g.year,
         SUM(CASE WHEN s.source = 'Coal'             THEN g.twh END) AS coal_twh,
         SUM(CASE WHEN s.source IN ('Wind','Solar')  THEN g.twh END) AS wind_solar_twh
  FROM fact_generation g
  JOIN dim_country c USING (country_id)
  JOIN dim_source  s USING (source_id)
  WHERE c.country = 'Germany'
  GROUP BY g.year
)
SELECT year, ROUND(coal_twh,1) AS coal_twh, ROUND(wind_solar_twh,1) AS wind_solar_twh,
       CASE WHEN wind_solar_twh > coal_twh THEN 'wind+solar ahead' ELSE 'coal ahead' END AS leader
FROM x
WHERE year BETWEEN 2005 AND 2025
ORDER BY year;
