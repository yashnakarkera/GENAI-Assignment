CONFLICT_TYPES = ["contradictory_results","methodological_disagreement","replication_failure",
                  "definition_scope_mismatch","effect_size_disagreement","outdated_information"]
TYPE_HELP = """- contradictory_results: the studies report opposing findings for the same question
- methodological_disagreement: differences in methods, data, evaluation or experimental setup lead to different conclusions
- replication_failure: a later study cannot reproduce a result reported by an earlier study
- definition_scope_mismatch: the apparent conflict comes from different definitions, populations or conditions
- effect_size_disagreement: same direction of effect, very different magnitudes
- outdated_information: a claim from an earlier paper is challenged by more recent evidence"""
OUTPUT_SPEC = f"""Return ONLY a JSON object (no markdown fences) with exactly these keys:
{{"conflicting_claim": "<the main claim on which the papers disagree>",
 "conflict_type": "<one of: {', '.join(CONFLICT_TYPES)}>",
 "explanation": "<2-4 sentences explaining the disagreement>"}}"""
def papers_block(a, b):
    return f"=== PAPER A ===\n{a}\n\n=== PAPER B ===\n{b}"

# Strategy 1: zero-shot, direct instruction
def zero_shot(a, b):
    return (f"Two scientific papers address the same research question. Identify where they conflict.\n\n"
            f"Allowed conflict types:\n{TYPE_HELP}\n\n{papers_block(a,b)}\n\n{OUTPUT_SPEC}")

# Strategy 2: one worked example (fictional pair, unrelated to the evaluation set)
EXAMPLE = """EXAMPLE
Paper A text: "We introduce SparseNet and show it improves top-1 accuracy on benchmark Y by 4 points over the baseline."
Paper B text: "We re-evaluate SparseNet on benchmark Y with a properly tuned baseline and find no significant improvement."
Correct answer:
{"conflicting_claim": "SparseNet improves accuracy on benchmark Y over the baseline",
 "conflict_type": "replication_failure",
 "explanation": "Paper A reports a 4-point gain, while Paper B repeats the evaluation with a stronger, tuned baseline and finds no significant gain. The disagreement stems from baseline strength, so Paper B fails to reproduce Paper A's headline result."}
"""
def few_shot(a, b):
    return (f"Two scientific papers address the same research question. Identify where they conflict.\n\n"
            f"Allowed conflict types:\n{TYPE_HELP}\n\n{EXAMPLE}\nNow the real task.\n\n{papers_block(a,b)}\n\n{OUTPUT_SPEC}")

# Strategy 3: structured comparison of the evidence before the verdict
def structured(a, b):
    return (f"Two scientific papers address the same research question. First compare them step by step, then decide.\n"
            f"Step 1: for each paper list its main claim, data/setup, and evidence.\n"
            f"Step 2: check whether the papers actually evaluate the same thing (same models, data, metric, conditions).\n"
            f"Step 3: decide the conflicting claim and the best-fitting conflict type; note if the available text is insufficient.\n\n"
            f"Allowed conflict types:\n{TYPE_HELP}\n\n{papers_block(a,b)}\n\n"
            f"Write your step-by-step comparison inside <analysis></analysis> tags, then output the final answer after it.\n{OUTPUT_SPEC}")

STRATEGIES = {"zero_shot": zero_shot, "few_shot": few_shot, "structured": structured}
