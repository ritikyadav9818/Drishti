"""Explicit deterministic test scope, shared by CI and local execution."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = 'backend/tests/'
CASES = [
    T + 'test_phase17_verify.py',
    T + 'test_phase9_dataset.py',
    T + 'test_phase17_results.py',
    *[T + 'test_phase11_finetune.py::' + name for name in (
        'test_shipped_defaults', 'test_deskew_diagnosis_is_recorded_without_personal_data',
        'test_finetune_log_shows_early_stopping_on_validation_only', 'test_summary_states_the_decision_with_the_numbers',
        'test_nothing_live_points_at_the_fine_tuned_reranker', 'test_summary_records_the_threshold_transfer_finding')],
    *[T + 'test_phase18_results.py::' + name for name in (
        'test_every_question_is_in_the_runs_exactly_once_and_none_lost_to_an_llm_error',
        'test_the_headline_numbers_and_that_no_wrong_answer_is_hiding_in_the_clean_eval',
        'test_every_real_photograph_question_is_scored_or_listed_as_unscored',
        'test_the_calibration_was_done_on_validation_questions_only')],
    '.github/scripts/portfolio_smoke.py',
]
# --noconftest is deliberate: the global application fixtures import the live Groq SDK.
# No app tests are deleted, modified, or silently marked as passed.
raise SystemExit(subprocess.call([sys.executable, '-m', 'pytest', '--noconftest', '-q', *CASES], cwd=ROOT))
