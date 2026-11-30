# Multi-select rule learning

Each instance represents one store, organization, venue or company with a fixed policy. For each candidate, the learner must determine whether it always applies, never applies, or applies under a condition on at most two of five profile attributes. A held-out case asks for the complete set of applicable IDs.

| Environment | Public task context | Dataset with training records and test cases | Selection target |
| --- | --- | --- | --- |
| Gift-box packing | [GB](GB/system.txt) | [GB01–GB12](../gift-box/source/data/) | Which shelf items belong in the box? |
| Supplier review | [PR](PR/system.txt) | [PR01–PR12](../../../storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/) | Which of the six checks apply? |
| Meeting-room setup | [MR](MR/system.txt) | [MR01–MR12](../meeting-room/source/data/) | Which devices should be on at the end? |
| Onboarding letters | [OL](OL/system.txt) | [OL01–OL12](../onboarding-letter/source/data/) | Which sections belong in the letter? |

The [message builder](__init__.py) combines each environment’s public task context with the [shared answer format](answer_format.txt). Interactive and single-response prompts share [five public fact definitions per environment](scenarios.py). The definitions map the wording in a work order to the fields used by the instance policy, including Boolean values and the supplier profile's named categories.

Each of the 48 instances contains 20 labeled historical trajectories and 12 test cases, giving 960 trajectories and 576 held-out cases. The first user message presents the case as an English gift-counter order, procurement request, room booking or welcome-letter assignment. Interactive work orders include the shelf, documents, switch positions or mail-merge fields needed to use the tools. Single-response cases present the profile in prose and ask for the applicable catalog IDs. In both protocols, reference material follows the same work order. Training histories retain the original actions, observations and outcomes.

## Run a case

For new GB, PR, MR, and OL experiments, use the prompt builders from `main` and run held-out cases through the interactive protocol by default. Use the original prompt revision to reproduce an archived run.

In GB, MR and OL, `steps[].observation.reward` labels individual actions in the training histories. Each required item, initially incorrect switch or required letter section can earn credit once per episode. The final outcome grades the complete result separately. Held-out cases provide no step scores for the current problem.

From the repository root, use Python 3.10 or later. These commands render the actual model messages, print public training histories as JSONL and grade a final answer.

```sh
python -m multi_select messages GB01 Q01
python -m multi_select messages MR01 Q04 --protocol interactive
python -m multi_select messages PR01 Q01 --condition given_rules
python -m multi_select histories MR01
python -m multi_select messages OL01 Q01 --condition direct20
python -m multi_select messages OL01 Q01 --condition skill --skill-file learned.md
python -m multi_select score GB01 Q01 --response '{"selected":["b","a"]}'
python -m unittest multi_select.test_selection
```

The direct condition supplies the public case alone. The given-rules condition appends the instance policy to the input. Both use the same system prompt and profile. The direct20 condition supplies the 20 public histories, and the skill condition accepts a learned reference. Author rules and answer keys are stored separately from public inputs.

## Interactive test trajectories

Run the same held-out case with the original tools using the Qwen3 vLLM setup in the [experiment guide](../../../experiments/README.md). Select one of `direct`, `given_rules`, `direct20` or `skill`. For `skill`, also pass `--skill-file` with the skill for that instance. Omit the case ID to run all twelve cases in the instance. Choose a new output directory for each run.

```sh
python -m multi_select interactive GB01 Q01 --condition direct --out results/gb01-hidden
python -m multi_select interactive GB01 Q01 --condition direct --feedback step --out results/gb01-step
```

The executor receives the initial task, issues one tool call and sees the resulting state before choosing its next action. The original submission and 12-call budget end the episode. By default the executor sees tool results and the grader records step rewards privately. `--feedback step` also sends the current action's reward to the executor. The terminal grade is computed after the episode. `run.json` records which feedback the executor received.

All four interactive environments share one token budget per turn across a reasoning request and a final action request. GB records `gb-choice-v1` and restricts the final call to its public action list. PR records `pr-json-object-v1`, and MR and OL record `two-stage-json-object-v1`. These three decoders require a single JSON object. The executor validates the tool and arguments and applies the usual episode budget and native grading. Use a fresh results directory when comparing decoding protocols.

For every interactive GB method, the work order and each nonterminal observation end with the observed box contents and a question about the next tool call. The run records this prompt as `gb-observed-box-next-action-v1` in `turn_prompt`.

`trajectories.jsonl` contains one record per completed test case. Each record uses the corresponding training history's fields, including `steps[].action`, `steps[].observation.reward` and the family's terminal `task_success`. PR keeps its nested inspection observation, MR its booking and initial switches, and OL its full work order and drafts. A malformed response can appear as raw text and an incomplete generation as `null`. The raw response text and the tool error are saved in the per-case `episode.json`.

## Scoring and paired baselines

The `selected_ids_v1` protocol accepts one JSON object with a single `selected` array. IDs are case-sensitive. Their order is unrestricted. Missing, extra, unknown or duplicate IDs earn zero credit, as does an incomplete or malformed final response. For GB01/Q01, both tea (`a`) and cookies (`b`) are required, so the example above earns full credit.

The results below used the earlier structured JSON case prompts. Qwen3-4B was evaluated on the same 576 cases per condition, using a matching per-case sampling seed, thinking enabled, temperature 0.6, top-p 0.95, top-k 20 and a 4,096-token output limit. The table counts exact matches, including invalid and truncated responses in the denominator.

| Environment | Direct | Given rules |
| --- | ---: | ---: |
| GB | 1/144 | 144/144 |
| PR | 0/144 | 142/144 |
| MR | 2/144 | 144/144 |
| OL | 0/144 | 144/144 |
| **All** | **3/576 (0.52%)** | **574/576 (99.65%)** |
