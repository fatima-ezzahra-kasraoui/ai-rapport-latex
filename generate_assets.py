from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
FIG = ROOT / 'figures'
FIG.mkdir(exist_ok=True)

# 1) Phishing model metrics on the report half of the development split (5 Dec 2026)
labels = ['Précision', 'Rappel', 'F1-score', 'Spécificité']
vals = [99.27, 94.71, 96.94, 99.44]
fig, ax = plt.subplots(figsize=(8.2, 4.2))
bars = ax.bar(labels, vals)
ax.set_ylim(0, 105)
ax.set_ylabel('Pourcentage (%)')
ax.set_title('Phishing Guard — résultats sur la moitié « rapport » du dev')
ax.grid(axis='y', alpha=.25)
for b, v in zip(bars, vals):
    ax.text(b.get_x()+b.get_width()/2, v+1, f'{v:.2f} %', ha='center', va='bottom', fontsize=9)
fig.tight_layout()
fig.savefig(FIG/'phishing_metrics_dev.png', dpi=220, bbox_inches='tight')
plt.close(fig)

# 2) Phishing per language: recall and FPR
langs = ['Arabe', 'Anglais', 'Espagnol', 'Français']
recall = [92.86, 95.71, 82.76, 98.31]
fpr = [0.0, 0.31, 0.0, 3.75]
x = np.arange(len(langs)); w=.36
fig, ax = plt.subplots(figsize=(8.2, 4.3))
b1 = ax.bar(x-w/2, recall, w, label='Rappel')
b2 = ax.bar(x+w/2, fpr, w, label='Taux de faux positifs')
ax.set_xticks(x, langs)
ax.set_ylim(0, 105)
ax.set_ylabel('Pourcentage (%)')
ax.set_title('Phishing Guard — résultats par langue (jeu de rapport dev)')
ax.legend(frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.12), ncol=2)
ax.grid(axis='y', alpha=.25)
for b, v in zip(b1, recall): ax.text(b.get_x()+b.get_width()/2, v+1, f'{v:.1f}', ha='center', fontsize=8)
for b, v in zip(b2, fpr): ax.text(b.get_x()+b.get_width()/2, v+1, f'{v:.2f}', ha='center', fontsize=8)
fig.tight_layout()
fig.savefig(FIG/'phishing_by_language.png', dpi=220, bbox_inches='tight')
plt.close(fig)

# 3) Confusion matrix phishing (TP 680, FP 5, TN 887, FN 38)
cm = np.array([[887, 5], [38, 680]])
fig, ax = plt.subplots(figsize=(5.6, 4.5))
im = ax.imshow(cm, cmap='Blues')
ax.set_xticks([0,1], ['Prédit légitime', 'Prédit phishing'])
ax.set_yticks([0,1], ['Réel légitime', 'Réel phishing'])
ax.set_title('Matrice de confusion — Phishing Guard')
for i in range(2):
    for j in range(2):
        ax.text(j, i, f'{cm[i,j]}', ha='center', va='center', fontsize=13, color='black')
fig.colorbar(im, ax=ax, fraction=.046, pad=.04, label='Nombre de messages')
fig.tight_layout()
fig.savefig(FIG/'phishing_confusion_matrix.png', dpi=220, bbox_inches='tight')
plt.close(fig)

# 4) Guard A detection rates before/after for selected external attack corpora
corpora = ['Jailbreaks réels', 'BIPIA', 'InjecAgent', 'JailbreakBench', 'Tensor Trust\nhijacking', 'Tensor Trust\nextraction', 'CyberSecEval\ndirect']
before = [68.0, 13.6, 4.8, 32.9, 80.0, 89.0, 33.9]
after = [69.4, 16.8, 4.8, 29.5, 78.2, 89.2, 32.8]
x=np.arange(len(corpora)); w=.36
fig, ax = plt.subplots(figsize=(10.2, 4.8))
b1=ax.bar(x-w/2,before,w,label='Avant')
b2=ax.bar(x+w/2,after,w,label='Après')
ax.set_xticks(x,corpora)
ax.set_ylim(0,105)
ax.set_ylabel('Taux de détection (%)')
ax.set_title('Guard A — comparaison sur des corpus d’attaques externes')
ax.legend(frameon=False)
ax.grid(axis='y',alpha=.25)
for b,v in zip(b1,before): ax.text(b.get_x()+b.get_width()/2,v+1,f'{v:.1f}',ha='center',fontsize=7)
for b,v in zip(b2,after): ax.text(b.get_x()+b.get_width()/2,v+1,f'{v:.1f}',ha='center',fontsize=7)
fig.tight_layout()
fig.savefig(FIG/'guard_a_external_attacks.png',dpi=220,bbox_inches='tight')
plt.close(fig)

# 5) Guard A benign false-positive rates before/after
benign=['NotInject','WildGuard\nlégitimes','Prompts ChatGPT\nordinaires','Alpaca','DODa\ndarija']
before=[19.8,21.1,24.7,1.0,9.1]
after=[15.9,21.5,25.1,0.8,2.1]
x=np.arange(len(benign))
fig,ax=plt.subplots(figsize=(9.2,4.5))
b1=ax.bar(x-w/2,before,w,label='Avant')
b2=ax.bar(x+w/2,after,w,label='Après')
ax.set_xticks(x,benign)
ax.set_ylabel('Taux de faux positifs (%)')
ax.set_ylim(0,30)
ax.set_title('Guard A — faux positifs sur des corpus légitimes sélectionnés')
ax.legend(frameon=False)
ax.grid(axis='y',alpha=.25)
for b,v in zip(b1,before): ax.text(b.get_x()+b.get_width()/2,v+.5,f'{v:.1f}',ha='center',fontsize=8)
for b,v in zip(b2,after): ax.text(b.get_x()+b.get_width()/2,v+.5,f'{v:.1f}',ha='center',fontsize=8)
fig.tight_layout()
fig.savefig(FIG/'guard_a_false_positives.png',dpi=220,bbox_inches='tight')
plt.close(fig)

# 6) Blind email challenge caveat
labels=['Blind — détection\nphishing','Blind — FP\nlégitimes','Blind2 — détection\nphishing','Blind2 — FP\nlégitimes']
before=[68.6,12.3,61.2,21.2]
after=[64.3,9.4,66.2,21.9]
x=np.arange(len(labels)); w=.36
fig,ax=plt.subplots(figsize=(9.5,4.5))
b1=ax.bar(x-w/2,before,w,label='Avant')
b2=ax.bar(x+w/2,after,w,label='Après')
ax.set_xticks(x,labels)
ax.set_ylim(0,80)
ax.set_ylabel('Pourcentage (%)')
ax.set_title('Phishing Guard — défis synthétiques blind et blind2')
ax.legend(frameon=False)
ax.grid(axis='y',alpha=.25)
for b,v in zip(b1,before): ax.text(b.get_x()+b.get_width()/2,v+.8,f'{v:.1f}',ha='center',fontsize=8)
for b,v in zip(b2,after): ax.text(b.get_x()+b.get_width()/2,v+.8,f'{v:.1f}',ha='center',fontsize=8)
fig.tight_layout()
fig.savefig(FIG/'phishing_blind_challenges.png',dpi=220,bbox_inches='tight')
plt.close(fig)
