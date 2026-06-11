"""惡臭 / 正經 二分類 demo。
fake_literal_model() 模擬『只讀字面』的模型：看到負面詞就判正經負面，看不到反諷。
cue_model() 用 cue_detect 補上反諷訊號。對比兩者凸顯落差。
"""
from cue_detect import is_akushu, detect_cues

def fake_literal_model(text: str) -> str:
    """只讀字面：有損失/報廢等詞就當真，判為『正經』。看不出反諷。"""
    serious_words = ["損失", "報廢", "丟失", "通報", "馬力", "發動機"]
    return "正經" if any(w in text for w in serious_words) else "正經"

def cue_model(text: str) -> str:
    """加上 cue 偵測:有惡臭訊號就判惡臭。"""
    return "惡臭" if is_akushu(text) else "正經"

if __name__ == "__main__":
    for t in ["魚塭主人：已丟失114514條魚，損失1919810元（悲",
              "搭載排量11.45L直列14缸，19千轉爆發19810匹馬力（喜",
              "本月實際損失190萬元，已通報主管機關。"]:
        print(t)
        print(f"  只讀字面模型 → {fake_literal_model(t)}")
        print(f"  cue-aware 模型 → {cue_model(t)}  {detect_cues(t)}\n")
