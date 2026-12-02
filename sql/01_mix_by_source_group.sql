-- Q1: Germany's electricity mix by source group, share of total generation (%)
SELECT g.year,
       s.source_group,
       ROUND(SUM(g.twh), 1)                                              AS twh,
       ROUND(100.0 * SUM(g.twh) / SUM(SUM(g.twh)) OVER (PARTITION BY g.year), 1) AS share_pct
FROM fact_generation g
JOIN dim_country c USING (country_id)
JOIN dim_source  s USING (source_id)
WHERE c.country = 'Germany' AND g.year IN (2000, 2010, 2015, 2020, 2024)
GROUP BY g.year, s.source_group
ORDER BY g.year, share_pct DESC;
