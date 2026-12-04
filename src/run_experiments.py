"""Run every prompting strategy on every pair and save JSON to outputs/.
Usage: export ANTHROPIC_API_KEY=...; python src/run_experiments.py [--model MODEL] [--dry-run]"""
import argparse, json, os, pathlib, re
from prompts import STRATEGIES
ROOT = pathlib.Path(__file__).resolve().parent.parent
PAIRS = ["pair1","pair2","pair3"]


def call_llm(prompt, model):
    from openai import OpenAI
    import time
    client = OpenAI(api_key=os.environ["GROQ_API_KEY"],
                    base_url="https://api.groq.com/openai/v1")
    r = client.chat.completions.create(model=model, temperature=0, max_tokens=4000,
                                       messages=[{"role": "user", "content": prompt}])
    time.sleep(2)  # stay under rate limits
    return r.choices[0].message.content

def parse(raw):
    raw = re.sub(r"<analysis>.*?</analysis>","",raw,flags=re.S).strip()
    raw = re.sub(r"^```(?:json)?|```$","",raw.strip(),flags=re.M).strip()
    m = re.search(r"\{.*\}", raw, flags=re.S)
    return json.loads(m.group(0))

if __name__=="__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default=os.environ.get("MODEL","openai/gpt-oss-120b"))
    ap.add_argument("--dry-run", action="store_true", help="write prompts only, no API calls")
    args = ap.parse_args()
    (ROOT/"outputs").mkdir(exist_ok=True)
    for pid in PAIRS:
        a = (ROOT/"data"/f"{pid}_a.txt").read_text(); b = (ROOT/"data"/f"{pid}_b.txt").read_text()
        for name, build in STRATEGIES.items():
            prompt = build(a,b)
            (ROOT/"outputs"/f"{pid}_{name}.prompt.txt").write_text(prompt)
            if args.dry_run: print("[dry]", pid, name, len(prompt),"chars"); continue
            raw = call_llm(prompt, args.model)
            (ROOT/"outputs"/f"{pid}_{name}.raw.txt").write_text(raw)
            try: out = parse(raw)
            except Exception as e: out = {"parse_error": str(e)}
            out.update({"pair_id":pid,"strategy":name,"model":args.model})
            (ROOT/"outputs"/f"{pid}_{name}.json").write_text(json.dumps(out,indent=2,ensure_ascii=False))
            print("[ok]", pid, name, out.get("conflict_type"))
