import json, pathlib
import matplotlib.pyplot as plt
root=pathlib.Path(__file__).parent
p=root/'sources'/'guard_a_selection_20261128.json'
d=json.loads(p.read_text())['candidates']; vals=[v for v in d.values() if v.get('measured')]; names=['LogReg','LogReg C=0,5','SVM','Complement NB','Random Forest','DeBERTa']
fig,axs=plt.subplots(1,2,figsize=(10,4.4),layout='constrained'); colors=['#26325C']+['#8294B6']*4+['#C89B4B']
for ax,metric,title in zip(axs,['f1','fpr'],['F1-score (%)','Faux positifs (%)']):
 a=[100*v[metric] for v in vals]; bars=ax.barh(names,a,color=colors); ax.invert_yaxis(); ax.bar_label(bars,fmt='%.2f',padding=3,fontsize=9); ax.set_title(title); ax.set_xlim(0,115 if metric=='f1' else 14); ax.grid(axis='x',alpha=.2); ax.set_axisbelow(True)
 if metric=='fpr': ax.axvline(2,color='#A04444',linestyle='--',label='Limite 2 %'); ax.legend(loc='lower right',fontsize=8)
fig.savefig(root/'figures'/'guard_a_ml_dl.png',dpi=220); plt.close(fig)
