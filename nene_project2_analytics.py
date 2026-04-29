"""
nene_project2_analytics.py -- Freight Cost & Transit Time
Employer: Nene Logistics Canada | Author: Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr
Note: contract=$2680 CAD/mo, transit_baseline=25.1d
"""
import numpy as np,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
SEED=1537;CONTRACT=2680;BASE_TT=25.1
# CONTRACT=$2680 CAD: monthly baseline freight cost | BASE_TT=25.1d: average transit time
LGREY="#F5F5F5";NAVY="#1B3A5C";TEAL="#00897B";RED="#C62828"
rng=np.random.default_rng(SEED);months=np.arange(1,25)
cost=CONTRACT+rng.normal(0,140,24)+5*months;cost=np.clip(cost,CONTRACT-380,CONTRACT+440)
tt=BASE_TT+rng.normal(0,1.5,24);tt=np.clip(tt,BASE_TT-3.8,BASE_TT+4.2)
fig,ax1=plt.subplots(figsize=(11.5,4),facecolor=LGREY);ax1.set_facecolor(LGREY)
ax1.bar(months,cost,color=TEAL,alpha=0.75,label="Freight Cost (CAD)")
ax2=ax1.twinx();ax2.plot(months,tt,color=RED,lw=2.2,marker="s",ms=4,label="Transit Time (days)")
ax1.set_xlabel("Month");ax1.set_ylabel("Freight Cost (CAD)",color=TEAL);ax2.set_ylabel("Transit Days",color=RED)
ax1.set_xticks(months);ax1.tick_params(axis="x",labelsize=7)
fig.legend(loc="upper left",bbox_to_anchor=(0.07,0.93),fontsize=8,framealpha=0.85)
ax1.set_title("Freight Cost & Transit Time -- 24 Months",color=NAVY,fontsize=12,fontweight="bold")
fig.savefig("nene_project2_chart.png",dpi=150,bbox_inches="tight",facecolor=LGREY);plt.close(fig)
print(f"Cost peak: ${np.max(cost):.0f} | Trough: ${np.min(cost):.0f} | TT peak: {np.max(tt):.1f}d")
