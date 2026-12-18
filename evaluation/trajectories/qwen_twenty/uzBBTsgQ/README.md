# Qwen Twenty held-out trajectories

For each instance, Qwen3-8B wrote one skill per training trajectory. The solver received all 20 skills in their original order.

Qwen3-4B used the [frozen skills](https://github.com/alex-jojo/bench/tree/c469d4c70c3dd524617160a4fd47905417c8ab85/skills/8b%20skill/qwen_twenty/) at temperature 0 with hidden feedback. The run finished on December 18, 2026 (UTC+8). Each of the 192 instances has 12 scored cases.

| Task family | Instances | Correct | Scored | Planned | Accuracy | Steps | Format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Boolean](boolean/) | 48 | 134 | 576 | 576 | 23.26% | 576 | 146 |
| [Multi-select](multi_select/) | 48 | 132 | 576 | 576 | 22.92% | 2,613 | 0 |
| [Dependency](dependency/) | 48 | 247 | 576 | 576 | 42.88% | 1,966 | 170 |
| [State prediction](state_prediction/) | 48 | 235 | 576 | 576 | 40.80% | 576 | 75 |
| **Total** | 192 | 748 | 2,304 | 2,304 | 32.47% | 5,731 | 391 |

## Read a trajectory

Open [PR01, case Q01](multi_select/PR01/cases/Q01/episode.json) for the opening messages, recorded steps, observations and grade. The [instance metrics](multi_select/PR01/metrics.json) include the solver settings, skill digests, scores and format errors. Use the family, instance and case ID together to identify a case.

Each multi-select case also includes its [native trajectory](multi_select/PR01/cases/Q01/trajectory.json). These 576 files describe the same interactions as the corresponding episodes. Count each episode once. Multi-select used interactive legal-action decoding and the OL v1 `add_section` profile.

The [summary](summary.json) gives totals and the source evaluation batch for each instance. Each instance contributes once, including any that completed before the final batch. Run `sha256sum -c SHA256SUMS` in this directory to check the JSON files.

The export includes unsuccessful attempts and format errors. It omits request logs, server endpoints, private backend transitions and grader fields containing reference answers or rules. The original run directories retain the transport logs.
