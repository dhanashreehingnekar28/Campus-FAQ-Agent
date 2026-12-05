# Evaluation analysis
| Question set | v1 | v2 keyword only | v2 semantic + keyword |
|---|---|---|---|
| dev (20, tuned on) | 20/20 | 20/20 | 20/20 |
| old held-out (10, now tuned on) | 5/10 | 10/10 | 10/10 |
| fresh (20) | 9/20 | 9/20 | 12/20 |
| fresh: answerable (12) | 1 | 1 | 4 |
| fresh: unanswerable refused (8) | 8 | 8 | 8 |
| fresh: wrong answers shown | 1 | 1 | 0 |

- The 10/10 is not evidence of generalisation: synonyms were added with those failures known.
- Synonym lists did not generalise (fresh stayed 9/20), which led to adding embeddings. So fresh is not fully unseen for the final design.
- Fresh is the number to quote: 12/20. Eight answerable questions are still refused.
- The 0.6 similarity threshold was chosen from dev and old held-out; lowering it to catch fresh misses would be tuning on the test.
- Small sets, four fictional documents, written by the same author as the code. Uploaded documents are not evaluated.
- The semantic run used an all-MiniLM-L6-v2 ONNX copy from an npm package (model.onnx hash matched a published export). Your machine downloads fastembed's own export, so rerun `evaluate.py` and report your numbers.
- Gemini mode: not evaluated live.
- Next: new questions from classmates; try AI mode or a re-ranker on them.
