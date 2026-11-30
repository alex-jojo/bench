# One-step state prediction

Each held-out question supplies the current state and one action. Submit the complete `next_state`. Board, Tank and Queue Editor compare ordered states. Rail Junction grades a set of undirected edges and uses the counterfactual split.

| Environment | Instances | Training evidence | Held-out cases | Execution and scoring |
| --- | --- | --- | --- | --- |
| [Board transitions](board/README.md) | P01–P12 | [P01](../../data/puzzle12_short_v5/P01/public/training/learner_pack.json) | [P01](../../data/puzzle12_short_v5/P01/public/test/questions.jsonl) | [Protocol](../../state_prediction_env/puzzle_prompts.py) · [Grader](../../skill_experiments/puzzle_adapter.py) |
| [Tank transitions](tank/README.md) | TK01–TK12 | [TK01](../../tank_env/data/TK01/public/histories.json) | [TK01](../../tank_env/data/TK01/public/questions.json) | [Protocol](../../tank_env/public.py) · [Grader](../../evaluation/baseline_suites.py) |
| [Queue Editor](queue-editor/README.md) | Q01–Q12 | [Q01](../../queue_editor_env/data/Q01/public/histories.json) | [Q01](../../queue_editor_env/data/Q01/public/questions.json) | [Protocol](../../queue_editor_env/public.py) · [Grader](../../evaluation/baseline_suites.py) |
| [Rail Junction](rail-junction/README.md) | R01–R12 | [R01](../../rail_junction_env/data/R01/public/histories.json) | [Shared stimuli](../../rail_junction_env/counterfactual/public/questions.json) | [Protocol](../../rail_junction_env/prompts.py) · [Grader](../../rail_junction_env/scoring.py) |

The numbered links open the first instance. Substitute another listed instance ID in that path. Shared sources identify instances within the file or in the linked loader.
