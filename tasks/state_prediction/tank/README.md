# Tank state prediction

**TK01** · [Training histories](../../../tank_env/data/TK01/public/histories.json) · [Held-out cases](../../../tank_env/data/TK01/public/questions.json) · [Protocol](../../../tank_env/public.py) · [Grader](../../../evaluation/baseline_suites.py) · [Native package](../../../tank_env/)

TK01–TK12 each contain a distinct rule table and 12 single-step questions, for 144 questions in total. A state lists the water levels in tanks A, B, C and D. V1 compares A with B, V2 compares B with C, and V3 compares C with D. The comparison uses the pre-action state. Each valve has one fixed rule for HIGH (left > right), EQUAL (left = right) and LOW (left < right). Effects are simultaneous and can extend to either of the other tanks. Water levels are nonnegative integers with a floor of zero and no upper bound.

## Instance files

Public questions provide the initial levels in `before` and the valve to open in `action`. Rule tables and answer keys are author files. Question IDs T01–T12 are local to each instance.

| Instance | Public questions | Rule table | Answer key |
| --- | --- | --- | --- |
| TK01 | [Questions](../../../tank_env/data/TK01/public/questions.json) | [Rules](../../../tank_env/data/TK01/private/rules.json) | [Answers](../../../tank_env/data/TK01/private/answers.json) |
| TK02 | [Questions](../../../tank_env/data/TK02/public/questions.json) | [Rules](../../../tank_env/data/TK02/private/rules.json) | [Answers](../../../tank_env/data/TK02/private/answers.json) |
| TK03 | [Questions](../../../tank_env/data/TK03/public/questions.json) | [Rules](../../../tank_env/data/TK03/private/rules.json) | [Answers](../../../tank_env/data/TK03/private/answers.json) |
| TK04 | [Questions](../../../tank_env/data/TK04/public/questions.json) | [Rules](../../../tank_env/data/TK04/private/rules.json) | [Answers](../../../tank_env/data/TK04/private/answers.json) |
| TK05 | [Questions](../../../tank_env/data/TK05/public/questions.json) | [Rules](../../../tank_env/data/TK05/private/rules.json) | [Answers](../../../tank_env/data/TK05/private/answers.json) |
| TK06 | [Questions](../../../tank_env/data/TK06/public/questions.json) | [Rules](../../../tank_env/data/TK06/private/rules.json) | [Answers](../../../tank_env/data/TK06/private/answers.json) |
| TK07 | [Questions](../../../tank_env/data/TK07/public/questions.json) | [Rules](../../../tank_env/data/TK07/private/rules.json) | [Answers](../../../tank_env/data/TK07/private/answers.json) |
| TK08 | [Questions](../../../tank_env/data/TK08/public/questions.json) | [Rules](../../../tank_env/data/TK08/private/rules.json) | [Answers](../../../tank_env/data/TK08/private/answers.json) |
| TK09 | [Questions](../../../tank_env/data/TK09/public/questions.json) | [Rules](../../../tank_env/data/TK09/private/rules.json) | [Answers](../../../tank_env/data/TK09/private/answers.json) |
| TK10 | [Questions](../../../tank_env/data/TK10/public/questions.json) | [Rules](../../../tank_env/data/TK10/private/rules.json) | [Answers](../../../tank_env/data/TK10/private/answers.json) |
| TK11 | [Questions](../../../tank_env/data/TK11/public/questions.json) | [Rules](../../../tank_env/data/TK11/private/rules.json) | [Answers](../../../tank_env/data/TK11/private/answers.json) |
| TK12 | [Questions](../../../tank_env/data/TK12/public/questions.json) | [Rules](../../../tank_env/data/TK12/private/rules.json) | [Answers](../../../tank_env/data/TK12/private/answers.json) |

Each instance covers all nine valve/comparison branches. Across the suite, each branch appears 16 times. Every instance includes a decrease clipped at zero and an increase above ten. All 288 test endpoints are distinct, and none occur among the states and targets of the published histories.

## Learning histories

TK01 through TK12 each publish twenty histories, ten successful and ten budget exhaustions. Recorded lengths span four to eight openings. Every goal is reachable. Each success group and each failure group identifies all nine valve/comparison effects. For each branch, at least one observation starts with four positive levels, allowing the signed unit changes to be read directly even when a tank ends at zero. All training states and goals are disjoint from both endpoints of all 144 held-out questions. Public training and test prompts give the HIGH, EQUAL and LOW comparison criteria.

In TK01, history H01 starts at `[8,4,2,3]` and targets `[8,6,2,7]`. The sequence V1, V2, V3, V1, V2, V3 reaches its target on the sixth opening. It provides two observations each of V1/HIGH, V2/HIGH and V3/LOW. The other histories supply the remaining evidence.

Each of the 12 held-out questions specifies one starting state and one valve opening. The set covers all nine branches, with four questions per valve and four per comparison. All 24 test endpoints are distinct and absent from the training states and targets. The set includes a decrease at zero and an increase above ten. The learner submits four integers in A, B, C, D order. A question earns one point when all four integers match. The main metric is the number of correct predictions divided by 12. The scorer also reports results for each valve and comparison.

## Run the suite

Use Python 3.10 or later from the directory containing `tank_env/`. The environment uses the standard library.

```sh
python -B -m tank_env instances
python -B -m tank_env show --instance TK04 --case T01 --condition direct
python -B -m tank_env show --instance TK04 --case T01 --condition given_rules
python -B -m tank_env score --instance TK04 --predictions predictions.jsonl
python -B -m tank_env histories --instance TK04 --id H01
python -B -m tank_env histories
python -B -m tank_env play --instance TK04 --id H01
python -B -m tank_env show --case T01
python -B -m tank_env show --case T01 --condition given_rules
python -B -m tank_env serve --case T01
python -B -m tank_env score --predictions predictions.jsonl
python -B -m unittest tank_env.test_tank tank_env.test_suite -v
```

`histories` emits the protocol, learning instruction and recorded histories. `play` starts a fresh training episode at the selected history's initial state and goal. Send one JSON action per line, such as `{"valve":"V1"}`. Each response gives the current levels, the goal, the remaining budget and terminal status.

`show` emits a public test prompt. `serve` emits the same prompt, accepts one line such as `{"next_state":[2,4,3,1]}`, and returns a recording acknowledgement. An invalid submission consumes the attempt. For offline scoring, supply JSONL with a question ID on each line, for example `{"id":"T01","next_state":[2,4,3,1]}`. These numbers illustrate the response format. Missing answers and invalid state predictions earn zero. Duplicate IDs, unknown IDs and malformed JSONL produce an input error.

## Author files

`show`, `serve` and `score` default to TK01. The direct prompt is shared across all instances. The given-rules condition adds the selected instance's rule table as a top-level `rules` object. The protocol explains how to look up `rules[action][comparison_case]` and apply its four changes simultaneously. Select a training instance with `histories --instance TKnn` or `play --instance TKnn`. To reproduce the TK02–TK12 expansion, run `python -B -m tank_env.build_suite` from the package's parent directory.

Each instance stores learner-facing records in its `public/` directory. The private rule table specifies one signed change per tank for each valve and comparison. The offline scorer reads the answer key from the selected instance’s `private/` directory. For a model evaluation, supply the public learning pack (or a skill inferred from it) and the output of `show` for one question at a time.

`python -B -m tank_env.build` regenerates TK01. Run `python -B -m tank_env.short_histories` to regenerate all training packs against the frozen test split. The tests replay the histories, check reachability of failed goals, check split separation and branch balance, and reconstruct the one-step predictions using only public observations.
