# Qwen Merge20 held-out trajectories

For each instance, Qwen3-8B summarized the 20 individual Qwen Twenty skills in one new skill. This evaluation uses the December 18 collection at writer revision [`15b55c9e`](https://github.com/alex-jojo/bench/commit/15b55c9edbf0e10faed77740b5571d81acc9fbb4).

Qwen3-4B used the [frozen skills](https://github.com/alex-jojo/bench/tree/c469d4c70c3dd524617160a4fd47905417c8ab85/skills/8b%20skill/qwen_merge20/) at temperature 0 with hidden feedback. The run finished on December 18, 2026 (UTC+8). Each of the 192 instances has 12 scored cases.

| Task family | Instances | Correct | Scored | Planned | Accuracy | Steps | Format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Boolean](boolean/) | 48 | 146 | 576 | 576 | 25.35% | 576 | 33 |
| [Multi-select](multi_select/) | 48 | 103 | 576 | 576 | 17.88% | 2,656 | 0 |
| [Dependency](dependency/) | 48 | 203 | 576 | 576 | 35.24% | 1,995 | 83 |
| [State prediction](state_prediction/) | 48 | 234 | 576 | 576 | 40.62% | 576 | 13 |
| **Total** | 192 | 686 | 2,304 | 2,304 | 29.77% | 5,803 | 129 |

## Read a trajectory

Open [PR01, case Q01](multi_select/PR01/cases/Q01/episode.json) for the opening messages, recorded steps, observations and grade. The [instance metrics](multi_select/PR01/metrics.json) include the solver settings, skill digests, scores and format errors. Use the family, instance and case ID together to identify a case.

Each multi-select case also includes its [native trajectory](multi_select/PR01/cases/Q01/trajectory.json). These 576 files describe the same interactions as the corresponding episodes. Count each episode once. Multi-select used interactive legal-action decoding and the OL v1 `add_section` profile.

The [summary](summary.json) gives totals and the source evaluation batch for each instance. Each instance contributes once, including any that completed before the final batch. Run `sha256sum -c SHA256SUMS` in this directory to check the JSON files.

The export includes unsuccessful attempts and format errors. It omits request logs, server endpoints, private backend transitions and grader fields containing reference answers or rules. The original run directories retain the transport logs.
