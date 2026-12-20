from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
root=Path(__file__).resolve().parent
a=pd.read_csv(root/'long.csv')
a=a[a.branch=='cold'].copy()
a['perfect']=(a.matched==18);a['accuracy']=.5+a.matched/36
fig,ax=plt.subplots(1,2,figsize=(11,4.8))
fig.subplots_adjust(left=.075,right=.95,top=.74,bottom=.21,wspace=.32)
fig.text(.023,.915,'Six lights  /  How quickly do groups learn to share memory?',fontsize=16,weight='bold',color='#172934')
fig.text(.023,.844,'128 groups per layout   •   Two private bits per agent   •   Two shared bits   •   Random initial plans',fontsize=10,color='#485c69')
for j,(key,name) in enumerate([('perfect','Groups with perfect recall'),('accuracy','Mean expected recall')]):
    p=ax[j]
    for n,color,label in [(0,'#006c70','Two teams'),(1,'#b64924','Ring')]:
        y=a[a.network==n].groupby('step')[key].mean()
        p.plot(y.index,y,color=color,lw=2.3,label=label)
        p.text(7330,y.iloc[-1]+(0 if j==0 else .012 if n==0 else -.013),f'{y.iloc[-1]:.1%}',color=color,fontsize=10,weight='bold',va='center')
    p.set(xlim=(0,8350),xticks=[0,1800,3600,5400,7200],xlabel='Individual update opportunities',ylim=[(0,.65),(.5,1.01)][j])
    p.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    p.set_title(name,loc='left',weight='bold',fontsize=12,pad=10)
    p.grid(axis='y',color='#dfe5e6');p.spines[['top','right','left']].set_visible(False)
    p.tick_params(length=0,pad=5,labelsize=9)
ax[0].legend(frameon=False,loc='upper left')
ax[1].axhline(15/18,color='#6f7477',ls='--',lw=1)
ax[1].text(3500,.79,'Private ceiling 83.3%',color='#535f63',fontsize=9)
fig.text(.023,.032,'Each point averages all groups. Perfect recall requires all 18 responses to be correct across every possible light pattern.',fontsize=9,color='#485c69')
fig.savefig(root/'six-lights.png',dpi=165)
