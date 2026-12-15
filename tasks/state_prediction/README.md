# One-step state prediction

All skill writers receive the public branch conditions and the environment's
effect description in the system message. The descriptions explain board
updates, tank changes, queue rearrangements and rail edits. Q01 uses swaps
and moves. Q02–Q12 use one-based source positions. Writers infer the actual
update for each case from training histories. The solver also receives
reference and submission instructions. Only the Given Rules control supplies
the instance's rule table.

Each held-out question supplies the current state and one action. Submit the complete `next_state`. Board, Tank and Queue Editor compare ordered states. Rail Junction grades a set of undirected edges and uses the counterfactual split.

Each of the 48 instances has 20 distinct training questions and one recorded trajectory per question. A question specifies a starting state, a reachable goal and an action budget. Ten trajectories reach the goal and ten exhaust the budget without reaching it. A step is one click, valve opening or key press. Every trajectory records four to eight steps. The public observations in each outcome group identify the instance's transition rules within its supported rule family.

The offline checks replay the histories, recover the rules from the observations and compare their one-step predictions with the held-out answers. Run `python -B -m unittest verification.test_short_prediction_histories queue_editor_env.test_suite rail_junction_env.test_questions rail_junction_env.test_counterfactual` from an installed checkout.

| Environment | Instances | Training evidence | Held-out cases | Execution and scoring |
| --- | --- | --- | --- | --- |
| [Board transitions](board/README.md) | P01–P12 | [P01](../../storage/datasets/puzzle12_short_v5/P01/public/training/learner_pack.json) | [P01](../../storage/datasets/puzzle12_short_v5/P01/public/test/questions.jsonl) | [Protocol](board/source/puzzle_prompts.py) · [Grader](../../experiments/skill_experiments/puzzle_adapter.py) |
| [Tank transitions](tank/README.md) | TK01–TK12 | [TK01](tank/source/data/TK01/public/histories.json) | [TK01](tank/source/data/TK01/public/questions.json) | [Protocol](tank/source/public.py) · [Grader](../../evaluation/baseline_suites.py) |
| [Queue Editor](queue-editor/README.md) | Q01–Q12 | [Q01](queue-editor/source/data/Q01/public/histories.json) | [Q01](queue-editor/source/data/Q01/public/questions.json) | [Protocol](queue-editor/source/public.py) · [Grader](../../evaluation/baseline_suites.py) |
| [Rail Junction](rail-junction/README.md) | R01–R12 | [R01](rail-junction/source/data/R01/public/histories.json) | [Shared stimuli](rail-junction/source/counterfactual/public/questions.json) | [Protocol](rail-junction/source/prompts.py) · [Grader](rail-junction/source/scoring.py) |

The numbered links open the first instance. Substitute another listed instance ID in that path. Shared sources identify instances within the file or in the linked loader.
