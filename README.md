
cat > README.md <<'EOF'
# Detecting Scientific Conflicts with Prompting (Assignment 1)
Three paper pairs, three prompting strategies (zero_shot, few_shot, structured), JSON outputs, evaluation table.

## Setup
    pip install -r requirements.txt
    pip install openai
   

## Reproduce
    python src/run_experiments.py   # 3 pairs x 3 strategies -> outputs/*.json
    python src/evaluate.py          # -> results.csv
    python src/fill_scores.py       # records the manual claim/explanation scores
Optional: `python src/prepare_texts.py` re-extracts abstracts from papers/ (needs pdftotext). data/pair1_b.txt was pasted by hand from Wang (2019), which has no abstract.

## Layout
papers/ PDFs, data/ model inputs, gold/ reference answers, src/ code, outputs/ model outputs
EOF
git add .
git commit --amend --no-edit