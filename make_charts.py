import sqlite3, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
con = sqlite3.connect("energy.db")
BLUE="#1F4E79"
# Chart 1: Germany generation by source
df = pd.read_sql("""SELECT g.year, s.source, g.twh FROM fact_generation g
 JOIN dim_country c USING(country_id) JOIN dim_source s USING(source_id)
 WHERE c.country='Germany'""", con).pivot(index="year", columns="source", values="twh")
order=["Coal","Gas","Oil","Nuclear","Biofuel","Hydro","Solar","Wind"]
colors=["#4d4d4d","#8c8c8c","#bdbdbd","#9467bd","#8c564b","#17becf","#f2b134","#2ca02c"]
fig,ax=plt.subplots(figsize=(9,4.8)); ax.stackplot(df.index,[df[c] for c in order],labels=order,colors=colors)
ax.set_title("Germany: electricity generation by source (TWh)",loc="left",fontweight="bold",color=BLUE)
ax.set_xlim(2000,df.index.max()); ax.set_ylim(0,760); ax.legend(loc="upper left",ncol=4,fontsize=8,frameon=False)
ax.spines[["top","right"]].set_visible(False); ax.set_ylabel("TWh")
fig.text(0.01,0.01,"Source: Our World in Data / Ember (energy-data). Latest year may be provisional.",fontsize=7,color="gray")
plt.tight_layout(rect=(0,0.03,1,1)); plt.savefig("images/germany_mix.png",dpi=150); plt.close()
# Chart 2: renewable share vs carbon intensity, latest year
q = open("sql/03_country_ranking_latest.sql").read()
r = pd.read_sql(q, con)
fig,ax=plt.subplots(figsize=(7.5,5))
for _,x in r.iterrows():
    c="#d62728" if x.country=="Germany" else BLUE
    ax.scatter(x.renewable_pct,x.gco2_per_kwh,s=70,color=c); ax.annotate(x.country,(x.renewable_pct,x.gco2_per_kwh),xytext=(5,4),textcoords="offset points",fontsize=9)
ax.set_xlabel("Renewable share of electricity (%)"); ax.set_ylabel("Carbon intensity (gCO2/kWh)")
ax.set_title("Renewable share is not the same as clean power",loc="left",fontweight="bold",color=BLUE)
ax.spines[["top","right"]].set_visible(False)
plt.tight_layout(); plt.savefig("images/renewables_vs_carbon.png",dpi=150); plt.close()
