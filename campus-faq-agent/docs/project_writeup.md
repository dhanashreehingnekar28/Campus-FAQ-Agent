# Campus FAQ Agent: one-page write-up
**Problem.** Students need quick, reliable answers about department rules; guessing is risky.

**Solution.** A public student chat that quotes approved documents with citations or says "I don't know", and a password-protected admin dashboard to manage PDF, TXT and Markdown documents.

**Approach.** Local sentence embeddings (all-MiniLM-L6-v2) with BM25 keyword fallback and strict thresholds. Optional Gemini selection step whose quote is verified in code.

**Built with.** Python, Streamlit, fastembed, pypdf, pytest.

**Measurement.** 20 fresh paraphrased questions: first version 9/20, improved version 12/20, with all 8 unanswerable ones refused and no wrong answers shown. This set influenced the choice to add embeddings.

**What failed.** More synonyms looked perfect on known questions (10/10) but did nothing on new ones. Several paraphrases are still refused.

**Responsible use.** Citations, refusal by default, no stored questions, hashed admin password, fictional sample data.

**Limits.** Small evaluation, single admin account, temporary storage on free hosting, no OCR, AI mode untested live.

**Links.** Repo: [add] | Live demo: [add] | Video: [add]
