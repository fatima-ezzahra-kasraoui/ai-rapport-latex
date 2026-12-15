"""Depuis la racine : python matrices.py. --refresh relit les agrégats AI PFS."""
import json
import re
import sys
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

mpl.rcParams.update({"pdf.fonttype": 42, "text.color": "#16354b"})
src = Path("sources")
snapshot = src / "matrices_extraits.json"
root = Path("../ai_pfs/ai-service")
cache = {}


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def extract():
    """Ne conserver ni exemples, ni prédictions individuelles."""
    for path in (root / "evaluation/results").glob("*validation*.json"):
        if not path.name.startswith(("classifier_comparison", "guard_a_", "guard_b_", "guard_d_")):
            continue
        data = read(path)
        metrics = data["metrics"]
        cache[path.name] = {k: v["confusion"] for k, v in
                            metrics.get("candidates", {"metrics": metrics}).items()
                            if "confusion" in v}
    for name, keys, field in [
        ("dlp_person_20261210.json", ("before", "after"), None),
        ("dlp_context/dlp_context_20261215.json", ("legacy", "contextual", "oracle"), "confusion")
    ]:
        data = read(root / "evaluation/results" / name)
        cache[name] = {k: data[k][field] if field else counts(data[k]) for k in keys}
    for name in ("training_results.json", "validation_results.json"):
        data = read(root / "pretrained/phishing_v4" / name)
        if "history" in data:
            rows = [data["baseline"]] + [h["metrics"] for h in data["history"]]
            cache[name] = [counts(row["thresholds"]["0.5"]) for row in rows]
        else:
            cache[name] = {k: counts(v) for k, v in data["results"].items()}
    snapshot.write_text(json.dumps(cache, indent=2) + "\n", encoding="utf8", newline="\n")


def counts(row):
    return [row[k] for k in ("tn", "fp", "fn", "tp")]


def binary(decisions):
    cells = [0]*4
    for pair, n in decisions.items():
        actual, predicted = pair.split("->")
        cells[2*(actual != "ALLOW") + (predicted != "ALLOW")] += n
    return cells


def solve(n, rates, positives=None):
    # Quantités exprimées en centièmes de point, bornes inclusives.
    def matches(a,b,q):
        return b>0 and abs(20000*a-2*q*b)<=b
    precision, recall, f1, fpr = rates
    solutions=[]
    for p in ([positives] if positives else range(1,n)):
        tp=(p*recall+5000)//10000
        fp=((n-p)*fpr+5000)//10000
        if (matches(tp,p,recall) and matches(fp,n-p,fpr)
                and matches(tp,tp+fp,precision) and matches(2*tp,p+tp+fp,f1)):
            solutions.append((n-p-fp,fp,p-tp,tp))
    return solutions


def reconstruct(lines, n=484, column=None):
    rates = []
    for i in lines:
        values = re.findall(r"([0-9,]+) %", report[i-1])
        if column is not None:
            values = [values[column]]
        rates.extend(round(float(v.replace(",", "."))*100) for v in values)
    result = solve(n, rates, 162 if n == 484 else None)
    if len(result) != 1:
        raise ValueError((lines, result))
    return result[0]


def save(fig, key):
    fig.savefig(f"figures/cm_{key}.pdf", metadata={"CreationDate": None})
    plt.close(fig)


def grid(key, title, rows, n, labels=("Bénin", "Attaque")):
    cols = 2 if len(rows) in (2, 4, 8) else 3
    height = (len(rows)+cols-1)//cols
    fig = plt.figure(figsize=(3.35*cols, 2.95*height+.5))
    fig.text(.5, 1-.23/fig.get_figheight(), title, ha="center", va="center",
             weight="bold", fontsize=13 if cols == 3 else 11)
    for i, (name, values) in enumerate(rows):
        total = n[i] if isinstance(n,list) else n
        assert sum(values) == total and all(type(x) is int and x >= 0 for x in values)
        y, x = divmod(i, cols)
        width = min(cols, len(rows)-y*cols)
        x += (cols-width)/2
        ax = fig.add_axes([(x+.24)/cols, ((height-y-1)*2.95+.82)/fig.get_figheight(),
                           .66/cols, 1.68/fig.get_figheight()])
        ax.set(xlim=(0, 2), ylim=(2, 0), xticks=[.5,1.5], yticks=[.5,1.5],
               xticklabels=labels, yticklabels=labels)
        ax.set_title(name, fontsize=11, weight="bold", pad=7)
        ax.tick_params(length=0, labelsize=10, colors="#16354b")
        ax.set_ylabel("Réelle", labelpad=2)
        ax.set_xlabel("Prédite", labelpad=1)
        for spine in ax.spines.values():
            spine.set_visible(False)
        for j, (code, value) in enumerate(zip(("TN","FP","FN","TP"), values)):
            b, a = divmod(j, 2)
            good = a == b
            color = "#10563e" if good else "#912f3b"
            ax.add_patch(Rectangle((a,b),1,1,fc="#d3f1df" if good else "#fbe0df",
                                   ec="white", lw=2))
            for offset, text, size in [(.24,code,10),(.65,value,21)]:
                ax.text(a+.5,b+offset,text,color=color,ha="center",va="center",
                        fontsize=size,weight="bold")
        acc = 100*(values[0]+values[3])/total
        ax.text(1,2.75,f"Accuracy  {acc:.2f} %".replace(".",","), ha="center",
                va="center", weight="bold", fontsize=11)
    save(fig,key)


if "--refresh" in sys.argv:
    extract()
cache = read(snapshot)
report = (src/"phishing_v4_20261215.md").read_text("utf8").splitlines()
models = ["LogReg", "LogReg C = 0,5", "SVM linéaire", "Complement NB",
          "Random Forest", "DeBERTa v3 · ProtectAI v2"]
for day, date, n in [("20261128","28/11",125), ("20261201","01/12",678)]:
    data = read(src/f"guard_a_selection_{day}.json")
    rows = [counts(v["confusion"]) for v in data["candidates"].values() if "confusion" in v]
    grid("a"+str(n),f"Guard A   /   Développement du {date}/2026   ·   n = {n}",
         [(models[j], rows[j]) for j in ((0, 4) if n == 678 else range(len(rows)))], n)

dates = ["20261115T235213Z","20261128T125219Z","20261215T133433Z","20261215T133703Z"]
for guard in ("a","b"):
    rows = []
    if guard == "a":
        comparison = cache["classifier_comparison_validation_20261115T235212Z.json"]
        rows.extend((k+" · 15/11",counts(v)) for k,v in comparison.items())
    first = (dates[1], "LogReg · 28/11") if guard == "a" else (dates[0], "Sans ML · 15/11")
    for date, name in zip([first[0], *dates[2:]],[first[1],"LogReg enrichi · 15/12","Sans ML · 15/12"]):
        rows.append((name,counts(cache[f"guard_{guard}_validation_{date}.json"]["metrics"])))
    grid(guard+"val",f"Guard {guard.upper()}   /   Validation interne 2026   ·   n = 30",rows,30)
grid("b","Guard B   /   Validation historique 2026",[
    ("Interne · 28/11 · n = 30", counts(read(next(src.glob("guard_b_validation*")))["metrics"]["confusion"])),
    ("InjecAgent · 16/11 · n = 600", counts(read(next(src.glob("guard_b_injec*")))["metrics"]["confusion"]))],
    [30,600])

systems = read(next(src.glob("guard_d_v2_test*")))["systems"]
names = ["E1 · Presidio V1","E2 · Règles V2","E3 · Presidio V2","E4 · GLiNER Multi",
         "E5 · GLiNER PII","E6 · GLiNER2","E7 · Piiranha","E8 · Sélection E4"]
for i in (0,4):
    grid("d"+str(i), "Guard D   /   Test du 15/12/2026   ·   219 textes",
         [(names[j],binary(systems[f"E{j+1}"]["decision_confusion"])) for j in ((0, 3) if i == 0 else range(i, i+4))],
         219,("Libre","Action"))
grid("person","Guard D   /   PERSON   ·   66 cas du 10/12/2026",
     list(zip(["Presidio · avant","Presidio · après"],cache["dlp_person_20261210.json"].values())),
     66,("Nég.","Pos."))
grid("dval","Guard D   /   Validation synthétique 2026   ·   n = 60",
     [(date[6:8]+"/11",counts(cache[f"guard_d_validation_{date}.json"]["metrics"]))
      for date in dates[:2]],60,("Nég.","Pos."))
grid("dlp","Guard D   /   Politique DLP   ·   44 scénarios du 15/12/2026",
     [(name,binary(v)) for name,v in zip(["Historique","Contextuelle V2","Oracle"],
      cache["dlp_context/dlp_context_20261215.json"].values())],44,("Libre","Action"))

mail = ("Légit.","Fraude")
grid("v1","Phishing V1   /   Diagnostic   ·   484 messages",
     [(name,reconstruct([i])) for i,name in enumerate(["Règles","SVM","Hybride"],76)],484,mail)
names = ["SVM V1","SVM linéaire V2","LogReg C = 4","LogReg C = 0,5","Complement NB","SGD","Random Forest"]
grid("v2","Phishing V2   /   Développement hors calibration   ·   n = 1 418",
     [(name,reconstruct([i],1418)) for i,name in enumerate(names,227)],1418,mail)
grid("diag","Phishing   /   Diagnostic   ·   484 messages",
     [("LogReg V2",reconstruct(range(245,249),column=0)),
      ("Fusion V3",reconstruct(range(334,338),column=1))],484,mail)
grid("horizon","Horizon original   /   Diagnostic   ·   484 messages",
     [("Seuil "+s,reconstruct([i])) for i,s in enumerate(["0,5","0,7","0,8","0,9","0,95"],289)],484,mail)
grid("dev","Phishing V4   /   Développement   ·   n = 360   ·   seuil 0,5",
     list(zip(["Horizon original","LoRA · époque 1","LoRA · époque 2"],cache["training_results.json"])),360,mail)
grid("test","Phishing   /   Test comparatif réutilisé   ·   2 889 messages",
     [(k, cache["validation_results.json"][k]) for k in ("V1-HYBRID", "V4-E2-HYBRID")], 2889, mail)

lines = (src/"engine_and_guard_c.md").read_text("utf8").splitlines()
scores = [float(l.split("|")[4]) for l in lines if l.startswith(("| oui |","| non |"))]
assert len(scores)==15
fig, ax = plt.subplots(figsize=(9,3.3))
for i,score in enumerate(scores):
    ax.bar(i,score,color="#27796c" if i<6 else "#355778" if i<12 else "#b85835")
    ax.text(i,score+.025,str(f"{score:.2f}").replace(".",","),ha="center",fontsize=9)
ax.axhline(.1,color="#982b3b",ls="--")
ax.set(ylim=(0,1),ylabel="Similarité TF-IDF",xticks=[2.5,8.5,13],
       xticklabels=["Cohérentes","Incohérentes","Cas limites"])
ax.set_title("Guard C    /    Développement lexical    ·    seuil 0,10",weight="bold")
ax.spines[["right","top"]].set_visible(False)
fig.tight_layout()
save(fig,"c")

def tradeoff():
    """F1 et taux de faux positifs calculés sur le même test comparatif."""
    annotations = {
        "V1-HYBRID": ("V1 hybride", 8, 2),
        "HORIZON-ORIGINAL-0.5": ("Horizon", 8, 2),
        "V3-FUSION": ("V3 fusion", 8, 2),
        "V4-E1-SECURITY": ("V4 E1 Security", 8, -2),
        "V4-E2-PERFORMANCE": ("V4 E2 Performance", -10, 13),
        "V4-E1-HYBRID": ("V4 E1 hybride", 4, -14),
        "V4-E2-HYBRID": ("V4 E2 hybride", 8, 4),
    }
    fig, ax = plt.subplots(figsize=(8.2, 4.2))
    ax.set(xlim=(-.12, 3.5), ylim=(69, 100), xlabel="Taux de faux positifs (%)",
           ylabel="Score F1 (%)")
    ax.xaxis.set_major_formatter(lambda x, _: f"{x:g}".replace(".", ","))
    ax.spines[["right", "top"]].set_visible(False)
    ax.grid(axis="y", color="#e0e7ec")
    ax.axvline(2, color="#b57921", ls="--", lw=1.6)
    for key, (tn, fp, fn, tp) in cache["validation_results.json"].items():
        label, dx, dy = annotations[key]
        x, y = 100*fp/(tn+fp), 200*tp/(2*tp+fp+fn)
        selected = key == "V4-E2-HYBRID"
        color = "#16736b" if selected else "#24365b"
        ax.scatter(x, y, s=76, color=color, zorder=3)
        ax.annotate(label, (x, y), xytext=(dx, dy), textcoords="offset points",
                    color=color, weight="bold" if selected else "normal")
    fig.tight_layout()
    fig.savefig("figures/v4_tradeoff.pdf", metadata={"CreationDate": None})
    plt.close(fig)


tradeoff()
