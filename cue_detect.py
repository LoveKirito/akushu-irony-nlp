"""惡臭訊號偵測：抽取一句話裡的反諷線索(cue)。
偵測三類表面訊號：走私迷因數字、語尾情緒標記、誇飾數值。
這是 demo 規則版；真實版可換成學習式特徵或 LLM。
"""
import re

# 已知迷因數字(語言層面;成人語義一律略)
MEME_NUMBERS = ["1919810", "114514", "19810", "1145", "810", "364", "4649", "39"]
# 語尾情緒標記(全形括號 + 情緒字)
TAIL_MARK = re.compile(r"[（(][\s]*(悲|喜|惱|怒|無慈悲|哀|樂|驚)")
# 誇飾:出現超大/不合理數值
HYPERBOLE = re.compile(r"\d{5,}")

def detect_cues(text: str) -> dict:
    cues = {}
    hit_nums = [n for n in MEME_NUMBERS if n in text]
    if hit_nums:
        cues["走私數字"] = hit_nums
    tails = TAIL_MARK.findall(text)
    if tails:
        cues["語尾標記"] = tails
    if HYPERBOLE.search(text):
        cues["誇飾數值"] = HYPERBOLE.findall(text)
    return cues

def is_akushu(text: str) -> bool:
    """有任一強訊號就判惡臭(demo 規則)。"""
    return len(detect_cues(text)) > 0

if __name__ == "__main__":
    for t in ["魚塭主人：已丟失114514條魚，損失1919810元（悲",
              "本月實際損失190萬元，已通報主管機關。"]:
        print(t)
        print("  cues:", detect_cues(t), "→", "惡臭" if is_akushu(t) else "正經\n")
