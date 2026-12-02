-- Q4: Germany - year-over-year change in carbon intensity (window function LAG)
SELECT cy.year,
       ROUND(cy.carbon_gco2_per_kwh, 0) AS gco2_per_kwh,
       ROUND(cy.carbon_gco2_per_kwh
             - LAG(cy.carbon_gco2_per_kwh) OVER (ORDER BY cy.year), 0) AS yoy_change,
       ROUND(100.0 * (cy.carbon_gco2_per_kwh
             / LAG(cy.carbon_gco2_per_kwh) OVER (ORDER BY cy.year) - 1), 1) AS yoy_pct
FROM fact_country_year cy
JOIN dim_country c USING (country_id)
WHERE c.country = 'Germany' AND cy.year >= 2015
ORDER BY cy.year;
