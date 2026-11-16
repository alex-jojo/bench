# Shared pipeline offline regression tests

Mixed-mail tests use separate `OFFLINE_ONLY` fixtures with ten successful and ten
unsuccessful attempts per instance. They verify correctness-only feedback,
contracts, success/error routing, all six conditions, real pinned Combined
evolution, exact raw replay and absence of raw-record injection into evolution.

Run from the bench repository root:

```bash
python -B -m unittest skill_experiments.test_analysis_reports skill_experiments.test_pipeline skill_experiments.test_puzzle skill_experiments.test_upstream skill_experiments.test_mixed_mail -v
```

All model responses are deterministic mocks and network connections are blocked.
The small mail, native-ID PR01 suite and Puzzle fixtures are built in temporary
directories by `pipeline_test_support.py`, marked `OFFLINE_ONLY`, and are separate
from benchmark data, real trajectories and reported experimental scores. No
historical `output/` tree or removed environment builder is required.

Set `PIPELINE_TEST_TMPDIR` to an existing writable temporary directory if needed.
On the experiment server, use a new directory in media experiment storage.

Parser and real-evolver integration checks use the repository's `Trace2Skill`
checkout, or an explicit `TRACE2SKILL_TEST_SOURCE` directory. They enforce the
same clean pinned revision as the actual runner and do not replace its Git check.
When the checkout is absent these checks are explicitly skipped; unit tests
continue to run. With the pinned checkout, the normal suite including mixed
mail runs 30 checks: 27 pass and the three historical regressions below are
skipped unless configured. Adding `skill_experiments.test_trace_repairs` runs
the twelve engineering-repair checks as well (42 total, 39 pass, three skip).

Optional historical regressions accept external paths:

- `PIPELINE_REAL_REPORTS`: a saved real-report export containing `records.json`.
- `PIPELINE_PR01_REPORTS`: the historical verified-originals directory containing
  `data/` and `results/` for the R18 parsing regression.
- `PIPELINE_LEGACY_PUZZLE_PROMPTS`: an archived `english_transition_v2` directory
  for the explicitly selected legacy prompt-profile check.

These optional inputs are read only. Keep them outside Git. The current Puzzle
v3 prompt checks and the six-condition mail/native-ID PR01 checks use generated
fixtures and run without them. The obsolete BR01 business-tracing test is
archived separately; it is not part of the current four environments.

Workflow W01–W12 keeps its native execution/scoring driver while sharing the
pinned Trace2Skill extractor. Run `python -B -m unittest discover -s
workflow_dependency_env/tests -v` from the repository root. Its Trace2Skill
checks use OFFLINE_ONLY fixtures, block network connections and exercise the
actual pinned Combined evolver with mock replies. They cover 240 analysis
inputs, separate phase budgets, reference bundles, extraction failures and
saved-record tampering. Optional upstream checks skip explicitly if the
pinned checkout is absent. These are code checks, not model accuracy results.
