# Multi-select rule learning

Each instance represents one store, organization, venue or company with a fixed policy. For each candidate, the learner must determine whether it always applies, never applies, or applies under a condition on at most two of five profile attributes. A held-out case asks for the complete set of applicable IDs.

| Environment | System prompt | Dataset with training records and test cases | Selection target |
| --- | --- | --- | --- |
| Gift-box packing | [GB](GB/system.txt) | [GB01–GB12](../gift_box_env/data/) | Which shelf items belong in the box? |
| Supplier review | [PR](PR/system.txt) | [PR01–PR12](../storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/) | Which of the six checks apply? |
| Meeting-room setup | [MR](MR/system.txt) | [MR01–MR12](../meeting_room_env/data/) | Which devices should be on at the end? |
| Onboarding letters | [OL](OL/system.txt) | [OL01–OL12](../onboarding_letter_env/data/) | Which sections belong in the letter? |

Each of the 48 instances contains 20 labeled historical trajectories and 12 test cases, giving 960 trajectories and 576 held-out cases. The histories record the original interactive tasks. Each system prompt explains how to interpret their outcomes. At test time the model sees a profile and a catalog and responds once.

## Run a case

From the repository root, use Python 3.10 or later. These commands render the actual model messages, print public training histories as JSONL and grade a final answer.

```sh
python -m multi_select messages GB01 Q01
python -m multi_select messages PR01 Q01 --condition given_rules
python -m multi_select histories MR01
python -m multi_select messages OL01 Q01 --condition direct20
python -m multi_select messages OL01 Q01 --condition skill --skill-file learned.md
python -m multi_select score GB01 Q01 --response '{"selected":["b","a"]}'
python -m unittest multi_select.test_selection
```

The direct condition supplies the public case alone. The given-rules condition appends the instance policy to the input. Both use the same system prompt and profile. The direct20 condition supplies the 20 public histories, and the skill condition accepts a learned reference. Author rules and answer keys are stored separately from public inputs.

## Scoring and paired baselines

The `selected_ids_v1` protocol accepts one JSON object with a single `selected` array. IDs are case-sensitive and order is unrestricted. Each case has two metrics. `exact` is true only for a complete match. `partial_score` is 1 for an exact match, including an empty selection when nothing is required. A proper subset earns the number selected divided by the number required. Any extra, unknown or duplicate ID, malformed response or incomplete generation earns zero on both metrics.

For GB01/Q01, tea (`a`) and cookies (`b`) are required. Selecting just tea earns 0.5 partial credit and no exact match. Adding an unneeded item to either selection earns zero.

The table rescores saved Qwen3-4B selections from the original exact-match prompt. Both conditions used the same 576 cases and per-case sampling seeds, thinking enabled, temperature 0.6, top-p 0.95, top-k 20 and a 4,096-token output limit. Both percentages average over cases, including invalid and truncated responses.

| Environment | Cases per condition | Direct exact accuracy | Direct mean partial | Given rules exact accuracy | Given rules mean partial |
| --- | ---: | ---: | ---: | ---: | ---: |
| GB | 144 | 0.69% | 1.97% | 100.00% | 100.00% |
| PR | 144 | 0.00% | 7.71% | 98.61% | 98.61% |
| MR | 144 | 1.39% | 11.92% | 100.00% | 100.00% |
| OL | 144 | 0.00% | 28.50% | 100.00% | 100.00% |
| **All** | **576** | **0.52%** | **12.52%** | **99.65%** | **99.65%** |
