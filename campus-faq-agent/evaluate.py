"""Runs both test sets and writes docs/evaluation_report.md (expected vs actual)."""
import csv
from pathlib import Path
from faq_agent import FAQAgent
from semantic import load_embedder

ROOT = Path(__file__).parent

def run(name, agent):
    rows = []
    with open(ROOT / "tests" / f"{name}.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            actual = agent.ask(r["question"])["source"] or "IDK"
            rows.append((r["question"], r["expected"], actual, actual == r["expected"]))
    return rows

def main():
    out = ["# Evaluation report", "", "Built-in documents, no LLM. Correct = expected source section, or IDK.",
           "dev and heldout were used for tuning. fresh was written before the v2 code changes; its keyword-only",
           "result led to adding semantic search, so it is no longer fully unseen. Thresholds were chosen on dev/heldout.", ""]
    embed = load_embedder()
    modes = [("Keyword only", None)] + ([("Semantic + keyword", embed)] if embed else [])
    if not embed:
        out += ["Semantic model unavailable on this run.", ""]
    for mode, e in modes:
        agent = FAQAgent(embedder=e)
        for name in ("dev", "heldout", "fresh"):
            rows = run(name, agent)
            inside = [r for r in rows if r[1] != "IDK"]
            outside = [r for r in rows if r[1] == "IDK"]
            wrong = sum(r[2] != "IDK" and not r[3] for r in rows)
            c = lambda x: f"{sum(r[3] for r in x)}/{len(x)}"
            out += [f"## {mode}: {name} set", f"- Overall: {c(rows)}", f"- Answerable: {c(inside)}",
                    f"- Unanswerable (refusal): {c(outside)}", f"- Wrong answers shown: {wrong}", "",
                    "| # | Question | Expected | Actual | Result |", "|---|---|---|---|---|"]
            out += [f"| {i} | {q} | {x} | {a} | {'PASS' if ok else 'FAIL'} |" for i, (q, x, a, ok) in enumerate(rows, 1)]
            out.append("")
            print(mode, "|", name, c(rows), "answerable", c(inside), "refusal", c(outside), "wrong", wrong)
            for r in rows:
                if not r[3]:
                    print("  FAIL:", r)
    (ROOT / "docs" / "evaluation_report.md").write_text("\n".join(out), encoding="utf-8")

if __name__ == "__main__":
    main()
