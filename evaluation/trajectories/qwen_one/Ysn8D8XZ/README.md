# Qwen One held-out trajectories

Qwen3-8B read 20 training trajectories in a single prompt and wrote [one skill per instance](https://github.com/alex-jojo/bench/tree/a0a3b7bc5c79466b70b14c06d87da776ab86bef2/skills/8b%20skill/qwen_one). Qwen3-4B used each frozen skill on 12 held-out cases at temperature 0 with hidden feedback. The December 17, 2026 run used benchmark revision [`d23a531c`](https://github.com/alex-jojo/bench/commit/d23a531cb75c146d7e9a55ea48075216de2a8bcd).

| Task family | Instances | Correct | Scored | Planned | Accuracy | Steps |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Boolean](boolean/) | 48 | 150 | 576 | 576 | 26.04% | 576 |
| [Multi-select](multi_select/) | 48 | 147 | 576 | 576 | 25.52% | 2,869 |
| [Dependency](dependency/) | 48 | 215 | 576 | 576 | 37.33% | 2,088 |
| [State prediction](state_prediction/) | 48 | 138 | 576 | 576 | 23.96% | 576 |
| **Total** | **192** | **650** | **2,304** | **2,304** | **28.21%** | **6,109** |

## Read a trajectory

Open [PR01, case Q01](multi_select/PR01/cases/Q01/episode.json) to see the opening messages, ordered actions, observations and grade. Each `<family>/<instance>/cases/<case>/episode.json` represents one scored case, including unsuccessful attempts and format errors. Use all three identifiers together because instance names can repeat across families.

Multi-select used interactive legal-action decoding, including the OL v1 `add_section` profile. Each of its 576 cases also has a [native trajectory file](multi_select/PR01/cases/Q01/trajectory.json) for the same interaction. Count only `episode.json` files when counting cases. The recorded rewards are for analysis and were hidden from the solver.

Each [instance report](multi_select/PR01/metrics.json) lists case IDs, scores, solver settings and the SHA-256 digest of the skill used on each case. [Summary](summary.json) records the source run IDs and totals. Run `sha256sum -c SHA256SUMS` in this directory to verify all JSON files.

The export preserves every recorded turn and score. It omits server endpoints, request logs, author-only backend transitions and grader fields that disclose reference answers or rules (`expected`, `expected_decision`, `required_checks`, `missing`, `extra`, `transition` and `glyph`). Use the original run directories for transport-level replay.
