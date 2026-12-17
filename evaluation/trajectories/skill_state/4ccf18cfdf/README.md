# SkillState L2 held-out trajectories

On December 17, 2026, Qwen3-4B answered **889 of 2,268 cases correctly (39.20%)** using [189 frozen SkillState L2 skills](https://github.com/alex-jojo/bench/tree/b304b9c14adc1b96b426857d48822e58dcf5030d/skills/8b%20skill/skillstate/L2). Qwen3-8B wrote the skills with [revision e592fb9b](https://github.com/alex-jojo/bench/commit/e592fb9b3ef7ec1e78ca62010ad38ce16f02e141). Each instance had 12 held-out cases. The solver ran at temperature 0 with hidden feedback and eight concurrent case slots.

| Task family | Instances | Correct | Scored | Planned | Accuracy | Steps |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Boolean](boolean/) | 48 | 160 | 576 | 576 | 27.78% | 576 |
| [Multi-select](multi_select/) | 48 | 151 | 576 | 576 | 26.22% | 2,748 |
| [Dependency](dependency/) | 47 | 199 | 564 | 564 | 35.28% | 1,823 |
| [State prediction](state_prediction/) | 46 | 379 | 552 | 552 | 68.66% | 552 |
| **Total** | **189** | **889** | **2,268** | **2,268** | **39.20%** | **5,699** |

The plan excluded dependency instance CU07 because its L1 skill was a draft. State prediction instances P01 and R01 used an older L1 prompt and were also outside the plan.

## Inspect a case

Open [PR01, case Q01](multi_select/PR01/cases/Q01/episode.json) for the opening messages, actions, observations and grade. Each `<family>/<instance>/cases/<case>/episode.json` represents one scored case. The collection includes incorrect answers and format errors.

All 576 multi-select cases used interactive legal-action decoding, with the OL v1 `add_section` profile for onboarding letters. Each also has a [native trajectory](multi_select/PR01/cases/Q01/trajectory.json) for the same interaction. Count each case once using its episode file.

The [instance metrics](multi_select/PR01/metrics.json) include the solver settings, per-case skill digests and results. The [run summary](summary.json) identifies both runs and reports totals by family. Run `sha256sum -c SHA256SUMS` here to verify all 3,034 JSON files.

This export retains all recorded interaction steps and scores. It omits server endpoints, request logs, author-only backend transitions and private grader fields that reveal reference answers or rules.
