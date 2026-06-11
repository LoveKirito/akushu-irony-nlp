"""評估：比較『只讀字面模型』vs『cue-aware 模型』在惡臭/正經二分類的表現，
並計算與人類標註的一致度(簡化版 Cohen's κ)。
"""
import json
from pathlib import Path
from collections import Counter
from classify import fake_literal_model, cue_model

DATA = Path(__file__).parent / "data" / "sample.jsonl"

def load():
    return [json.loads(l) for l in Path(DATA).read_text(encoding="utf-8").splitlines() if l.strip()]

def acc(gold, pred):
    return sum(g==p for g,p in zip(gold,pred))/len(gold)

def macro_f1(gold, pred):
    labels=set(gold)|set(pred); f=[]
    for L in labels:
        tp=sum(g==L and p==L for g,p in zip(gold,pred))
        fp=sum(g!=L and p==L for g,p in zip(gold,pred))
        fn=sum(g==L and p!=L for g,p in zip(gold,pred))
        pr=tp/(tp+fp) if tp+fp else 0; rc=tp/(tp+fn) if tp+fn else 0
        f.append(2*pr*rc/(pr+rc) if pr+rc else 0)
    return sum(f)/len(f) if f else 0

def kappa(gold, pred):
    po=acc(gold,pred)
    n=len(gold); cg=Counter(gold); cp=Counter(pred)
    pe=sum((cg[k]/n)*(cp[k]/n) for k in set(gold)|set(pred))
    return (po-pe)/(1-pe) if (1-pe) else 1.0

def run():
    rows=load(); gold=[r["label"] for r in rows]
    lit=[fake_literal_model(r["text"]) for r in rows]
    cue=[cue_model(r["text"]) for r in rows]
    print(f"樣本數: {len(rows)}  標籤分布: {Counter(gold)}\n")
    print(f"{'模型':<16}{'Accuracy':>10}{'Macro-F1':>10}{'κ vs 人類':>12}")
    print(f"{'只讀字面':<16}{acc(gold,lit):>10.3f}{macro_f1(gold,lit):>10.3f}{kappa(gold,lit):>12.3f}")
    print(f"{'cue-aware':<16}{acc(gold,cue):>10.3f}{macro_f1(gold,cue):>10.3f}{kappa(gold,cue):>12.3f}")
    print("\n(只讀字面模型把惡臭句當正經 → 與人類一致度低;cue-aware 補上反諷訊號後大幅提升)")

if __name__ == "__main__":
    run()
