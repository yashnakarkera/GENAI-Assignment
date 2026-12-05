# Detecting Scientific Conflicts with Prompting

## Setup
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt        # must include: openai
export GROQ_API_KEY=your_key_here      # never commit the key

## Reproduce
1. python src/run_experiments.py       # 3 pairs x 3 strategies -> outputs/*.json (model: openai/gpt-oss-120b, temperature 0)
   (python src/run_experiments.py --dry-run writes the prompts only, no API calls)
2. python src/evaluate.py              # compares outputs/ with gold/ -> results.csv (type match is automatic)
3. python src/fill_scores.py           # fills the manual claim and explanation scores, prints totals

## Layout
papers/   source PDFs (Wang 2019: doi 10.1017/pan.2018.40)
data/     input text for each paper (abstracts; Wang's opening paragraphs)
gold/     reference answers pair1-3.json
outputs/  prompts, raw replies and parsed JSON per pair/strategy
src/      prompts.py, run_experiments.py, evaluate.py, fill_scores.py, prepare_texts.py
(prepare_texts.py regenerates data/ from papers/; data/ is already committed, so it is optional)

## Notes
Scores in fill_scores.py are manual judgements against the gold labels.
Outputs can vary slightly between runs even at temperature 0.