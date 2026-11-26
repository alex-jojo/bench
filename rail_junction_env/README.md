# Rail Junction

Each instance has five stations (A through E) and three buttons (K1 through K3). A map lists every track currently present. Tracks are undirected, so `AB` joins A and B in both directions. Stations with no tracks are still on the map.

For an instance such as R01, open [the button assignments](data/R01/public/inspection_pairs.json) and [the twenty histories](data/R01/public/histories.json). The same layout is used for R02 through R12.

Before each press, classify the two stations assigned to the button. They are **directly connected** if there is a track between them, **indirectly connected** if they can reach each other only via other stations, and **disconnected** if there is no route. The selected button and this relationship determine which single track to add or remove. A redundant addition or removal leaves the map unchanged. Each instance keeps its transition rules fixed across histories.

Each history provides the starting map (`initial`), the exact target map (`goal`), the maximum number of presses (`budget`), and the observed sequence (`steps`). Read each step as the full map `before` the press, the chosen `key`, and the full map `after`. The first visit to the goal ends the episode with `reward` 1. Exhausting the budget without reaching the goal gives `reward` 0.

The 20 histories per instance include ten successes and ten failures. Each recorded walk takes four to eight presses and visits a new map at every step. Every goal is reachable within its budget and requires at least four presses from its initial map. Each outcome group demonstrates all nine button-relationship combinations.

## One-press prediction

All twelve instances use the [same prompt template](system_prompt.txt). All conditions describe the three connectivity cases for the assigned pair. The renderer selects its evidence instruction from the fields actually sent. A request with `rules` asks the model to apply the table directly. A request with `histories` asks it to infer the applicable edit from the examples. A request with neither field asks for its best prediction from the visible map and button assignments.

Each instance has twelve [public questions](data/R01/public/questions.json). Give the model the current instance's button assignments and histories, and present one question at a time with this instruction:

> Start with the tracks listed in `before`. Press the button in `action` once. Return one JSON object with the single field `next_state` containing every track present after the press. For example, `{"next_state":["AB","CE"]}` describes two tracks. Use `{"next_state":[]}` for an empty map.

The evaluator's [answer key](data/R01/private/answers.json) maps each question ID to its complete resulting track set. Compare sets of undirected tracks. The order of tracks and the order of the two endpoints do not affect correctness.

Strict accuracy is the fraction of questions with a valid `next_state` object and the correct track set. Format compliance counts valid objects regardless of correctness. The separate semantic diagnostic also recognizes a prediction object inside a code fence or following an explicit final-answer label. Unfinished reasoning and missing final maps receive zero credit. All three rates use all evaluated items as their denominator. To regrade saved responses, run `python -m rail_junction_env.scoring RUN_DIRECTORY` on a run containing `scored.jsonl`. See `answer_metrics.json` for rates and `answer_grades.jsonl` for item-level decisions.

All 144 starting maps are distinct. Both endpoints of every question are held out from the initial maps, goals and maps before and after every training press across all twelve instances. Each button has four questions per instance. All nine button/relationship branches include an observable edit.

The endpoint-isolated edition replaces 61 question inputs and answers from the original split. Each replacement keeps its question ID, button and connectivity branch. Three five-press histories were revised to release maps needed by the held-out questions (R04/H08, R05/H17 and R06/H02). Each reward group still uniquely determines all nine edits within an instance. Use the matching data revision when comparing saved predictions.

From the project root, run `python -m rail_junction_env.build_questions` to regenerate the questions from the current histories and approved rules. Run `python -m unittest rail_junction_env.test_questions` to check the stored split and answers against the public learning evidence.

## Counterfactual diagnostic

The [public stimuli](counterfactual/public/questions.json) and [private case assignments and answers](counterfactual/private/cases.json) define a separate set of 12 questions per instance. Station and button names are consistently mapped to a common public layout for each instance. The same mapping applies to its histories, questions and given rules. Each stimulus is evaluated in several original rule worlds, with a distinct correct output in every world. Every correct edit changes one track other than the inspected pair. The held-out inputs exclude all original and relabeled public history maps in their displayed coordinates, and also exclude training maps and the instance's original test maps in its native coordinates.

Run `python -m rail_junction_env.counterfactual show R01 S01 direct` to render the two actual chat messages. Use `histories` to include the twenty relabeled histories or `given_rules` to include the explicit table. Keep instance IDs, stimulus IDs, private assignments and prior answers out of the model context. Use a fresh conversation per item. For the zero-history condition, generate one prediction per distinct public stimulus and score it against every assigned world. This also keeps stochastic decoding from assigning different guesses to byte-identical prompts. Report both item accuracy and the fraction of groups for which all assigned worlds were solved.

The diagnostic selects items that distinguish the hidden rules and excludes unchanged maps and edits of the inspected pair. Use the original split for nine-branch coverage. Run `python -m unittest rail_junction_env.test_counterfactual` to verify the diagnostic independently from the supplied histories. Regeneration uses `python -m rail_junction_env.counterfactual build` with SciPy's mixed-integer optimizer.
