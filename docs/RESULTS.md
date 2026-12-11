# Recorded results and interpretation

The portfolio visuals summarize [Phase 18 report](../eval/results/phase18/report.json); they do not represent a new experiment. See [the complete historical summary](../eval/results/SUMMARY.md) for detailed protocol and failed criteria.

- Clean set: 171 questions (129 answerable, 42 unanswerable). The verified gate answered 128 correctly, refused one answerable question, and refused all 42 unanswerable questions. Two of 128 answers were unsupported by the evaluation's box-overlap rule (1.56%); correct-answer and support counts are different concepts.
- Colloquial set: 53 questions (35 answerable, 18 unanswerable). 33/35 correct and 18/18 unanswerable refused; 11/12 correct Hinglish answerable questions versus 5/12 at baseline.
- The real sets include 118 questions. 45 correct answerable, four wrong answerable, 39 answerable refused, 27 unanswerable refused and three unanswerable answered. These sum to 118. No live OCR/LLM retest was performed by the portfolio update.
- Latency: 30 colloquial questions; 1,556 ms median and 1,968 ms p95, original environment. This does not predict CPU speed or future API latency.
- The final report lists failed criteria, including incorrect flowchart answers and a correct answer refused by the OCR span check. Do not describe the system as hallucination-free.
- The clean evaluation's threshold baseline was rescored under the recorded comparison protocol. Results across older phases may use different scorers and question sets.
- Public real-document evaluation exports contain redacted personal identifiers. Historical scores are retained without claiming exact reproduction of private originals.

The chart is based on the stored count values; no experimental result file or frontend evaluation value has been changed.
