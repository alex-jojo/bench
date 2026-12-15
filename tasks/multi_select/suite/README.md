# Multi-select rule learning

Each instance represents one store, organization, venue or company with a fixed policy. For each candidate, the learner must determine whether it always applies, never applies, or applies under a condition on at most two of five profile attributes. A held-out case asks for the complete set of applicable IDs.

| Environment | Public task context | Dataset with training records and test cases | Selection target |
| --- | --- | --- | --- |
| Gift-box packing | [GB](GB/system.txt) | [GB01–GB12](../gift-box/source/data/) | Which shelf items belong in the box? |
| Supplier review | [PR](PR/system.txt) | [PR01–PR12](../../../storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/) | Which of the six checks apply? |
| Meeting-room setup | [MR](MR/system.txt) | [MR01–MR12](../meeting-room/source/data/) | Which devices should be on at the end? |
| Onboarding letters | [OL](OL/system.txt) | [OL01–OL12](../onboarding-letter/source/data/) | Which sections belong in the letter? |

The [message builder](__init__.py) combines each environment’s public task context with the [shared answer format](answer_format.txt). Interactive and single-response prompts share [five public fact definitions per environment](scenarios.py). The definitions map the wording in a work order to the fields used by the instance policy, including Boolean values and the supplier profile's named categories.

Each of the 48 instances contains 20 distinct training profiles, one labeled trajectory per profile and 12 held-out cases, giving 960 trajectories and 576 held-out cases. Each case is presented as an English gift-counter order, procurement request, room booking or onboarding work order. Interactive work orders include the shelf, documents, device catalog or section catalog needed to use the tools. [OL v3](../onboarding-letter/README.md) uses `add_section` with an ID. The environment fills the template fields automatically. Single-response cases present the profile in prose and ask for the applicable catalog IDs. Reference material follows the work order. Direct20 supplies the completed training records as JSON lines. Each history records the opening work order, actions, observations and terminal outcome.

Both skill creation and evaluation include the same [policy guidance](scenarios.py) on option names. It tells the model that everyday expectations can differ from the policy and directs it to the available evidence. This applies to interactive and single-response runs, including the expanded OL draft view. Archived training chats retain their original system messages.

During skill creation, all methods receive a [shared suggestion](scenarios.py) to express inferred rules using the public fields and values in Boolean expressions and to preserve uncertainty. The suggestion gives no examples or rule templates. Held-out prompts omit this writing advice.

## Run a case

All GB, PR, MR and OL methods default to interactive legal-action decoding with Qwen3-4B. The evaluator loads its matching local tokenizer from `storage/models/Qwen3-4B` or `--tokenizer PATH`. OL uses the expanded draft view and current company policies with hidden feedback. The explicit flags `--protocol interactive --legal-actions` and, for OL, `--ol-v1-id-only` remain valid. Use the original revision to reproduce an archived run.

In GB, MR and OL, `steps[].observation.reward` labels individual actions in the training histories. Each required item, device or letter section can earn credit once per episode. The final outcome grades the complete result separately. Held-out cases provide no step scores for the current problem.

From the repository root, use Python 3.10 or later. The messages command previews the interactive opening used by the shared evaluator. Pass `--protocol selection` to preview a single-response question for the set grader.

```sh
python -m multi_select messages GB01 Q01
python -m multi_select messages GB01 Q01 --protocol selection
python -m multi_select messages PR01 Q01 --condition given_rules
python -m multi_select histories MR01
python -m multi_select messages OL01 Q01 --condition direct20
python -m multi_select messages OL01 Q01 --condition skill --skill-file learned.md
python -m multi_select score GB01 Q01 --response '{"selected":["b","a"]}'
python -m unittest multi_select.test_selection
```

The direct condition supplies the public case alone. The given-rules condition appends the instance policy to the input. Both use the same system prompt and profile. The direct20 condition supplies the 20 public histories, and the skill condition accepts a learned reference. Author rules and answer keys are stored separately from public inputs.

All four environments use the [same rule format](given_rules.py) for `given_rules` in both protocols. Each catalog ID has one line with `always`, `never` or `when` followed by field comparisons. Field names and values match the public fact definitions. Conditions use `and` and inclusive `or`. For example, `- y: when support_requested=true or normally_remote=false` includes `y` when either comparison holds or both do. The work order stays in English. Only the Given Rules baseline receives the instance policy. PR's inspection and reporting instructions remain in the interactive work order.

## Interactive test trajectories

Run held-out cases with the shared evaluator. Set `OPENAI_COMPATIBLE_BASE_URL` to the model API root ending in `/v1`.

```sh
python -m skill_experiments eval multi_select GB01 direct --out runs/gb01/direct
```

Use `--case Q01` to run one case or `--protocol selection` for a single-response evaluation.

The executor receives the initial task, issues one tool call and sees the resulting state before choosing its next action. The original submission and 12-call budget end the episode. By default the executor sees tool results and the grader records step rewards privately. `--feedback step` also sends the current action's reward to the executor. The terminal grade is computed after the episode. `metrics.json` records which feedback the executor received.

For interactive Qwen3-4B, `metrics.json` records `answer_protocol=multi-select-legal-action-v1`. Each turn sends two vLLM completion requests at temperature 0 by default, with separate cache salts and a shared 8,192-token budget. The first request allows free reasoning. The second uses `structured_outputs` to generate one action. GB, MR and OL allow every public catalog ID and the terminal action. PR accepts inspections and reports for the current application under the public grammar, including incorrect findings and evidence bindings. The native grader checks correctness. Missing tokenizer files or unsupported structured outputs stop the run.

The optional OL step-feedback experiment uses the compact draft with the same legal actions. Single-response selection and other solver models retain `single-chat-thinking-v1`. Archived runs replay with their recorded decoding protocol.

For every interactive GB method, the work order and each nonterminal observation end with the observed box contents and a question about the next tool call. The run records this prompt as `gb-observed-box-next-action-v1` in `turn_prompt`.

MR v2 records `mr_enable_only_v2` in `turn_prompt`. Every booking starts with an empty on-list. Use `enable_device` once per required device, then `ready` to submit. Its [training records](../meeting-room/README.md#training-records) store the English organizer request and the actions with their scores.

`native/<method>/cases/<case>/trajectory.json` contains the completed trajectory. Each record uses the corresponding training history's fields, including `steps[].action`, `steps[].observation.reward` and the family's terminal `task_success`. PR keeps its nested inspection observation. [MR v2](../meeting-room/README.md) and [OL v3](../onboarding-letter/README.md#training-records) use `initial.request`, `steps` and `outcome`. The two environments keep per-call rewards, cumulative points, the final score and the exact grade. Each training directory also includes `chat_history_v1.jsonl` for replay. A malformed response can appear as raw text and an incomplete generation as `null`. The raw response text and the tool error are saved in the per-case `episode.json`.

## Scoring and paired baselines

The `selected_ids_v1` protocol accepts one JSON object with a single `selected` array. IDs are case-sensitive. Their order is unrestricted. Missing, extra, unknown or duplicate IDs earn zero credit, as does an incomplete or malformed final response. For GB01/Q01, both tea (`a`) and cookies (`b`) are required, so the example above earns full credit.

The [archived selection results](../../../archives/standalone-evaluators/selection-results.md) report the earlier structured prompts and their original sampling settings.
