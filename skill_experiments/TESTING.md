# Shared pipeline offline regression tests

Run from the bench repository root:

```bash
python -B -m unittest skill_experiments.test_analysis_reports skill_experiments.test_pipeline skill_experiments.test_puzzle skill_experiments.test_upstream -v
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
continue to run. With the pinned checkout, the normal suite runs 23 checks:
20 pass and three historical regressions below are skipped unless configured.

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
