"""Extract the input text of each paper into data/<pair>_<a|b>.txt using pdftotext.
Needs the PDFs in papers/ (see README for sources) and poppler (pdftotext) installed.
Pair 1 paper B (Wang 2019, a comment) has no abstract, so its opening paragraphs are used."""
import re, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = {  # key: (pdf, start marker, end marker)
 "pair1_a": ("pair1_a_muchlinski2016.pdf", "The most commonly used", "1 Prediction"),
 "pair1_b": ("pair1_b_wang2019.pdf", "In an interesting and provocative paper", "2 Spot the Error"),
 "pair2_a": ("pair2_a_mitchell2023.pdf", "The increasing fluency", "1. Introduction"),
 "pair2_b": ("pair2_b_weberwulff2023.pdf", "Abstract", "1. Introduction"),
 "pair3_a": ("pair3_a_blair2020.pdf", "Abstract", "Keywords"),
 "pair3_b": ("pair3_b_kapoor2023.pdf", "SUMMARY", "INTRODUCTION"),
}
def page_text(pdf, first=1, last=2):
    return subprocess.run(["pdftotext","-f",str(first),"-l",str(last),str(pdf),"-"],
                          capture_output=True,text=True,check=True).stdout
for key,(pdf,start,end) in CFG.items():
    p = ROOT/"papers"/pdf
    if not p.exists():
        print(f"[skip] {key}: {pdf} missing"); continue
    t = re.sub(r"\s+"," ",page_text(p))
    i = t.find(start); j = t.find(end, i+1)
    if i<0 or j<0:
        print(f"[warn] {key}: markers not found, saving pages 1-2; trim by hand"); chunk=t
    else:
        chunk = t[i:j]
    chunk = re.sub(r"\s+\d{1,2}$","",chunk.strip())
    if key == "pair2_a" and "project information." in chunk:  # abstract ends here; rest is intro/figure text
        chunk = chunk[:chunk.index("project information.")+len("project information.")]
    (ROOT/"data"/f"{key}.txt").write_text(chunk, encoding="utf-8")
    print(f"[ok] {key}: {len(chunk)} chars")
