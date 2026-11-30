# Rail Junction

**R01** · [Training histories](../../../rail_junction_env/data/R01/public/histories.json) · [Held-out cases](../../../rail_junction_env/counterfactual/public/questions.json) · [Protocol](../../../rail_junction_env/prompts.py) · [Grader](../../../rail_junction_env/scoring.py) · [Native package](../../../rail_junction_env/)

The current split uses 30 public stimuli with 12 assigned to each instance. The [counterfactual loader](../../../rail_junction_env/counterfactual.py) relabels historical tracks before induction and resolves the assigned test questions.

Each instance has five stations (A through E) and three buttons (K1 through K3). A map lists every track currently present. Tracks are undirected, so `AB` joins A and B in both directions. Stations with no tracks are still on the map.

The counterfactual renderer maps the twenty training histories for each rule world into the common public layout. K1 inspects AB, K2 inspects CD and K3 inspects BE.

Before each press, classify the two stations assigned to the button. They are **directly connected** if there is a track between them, **indirectly connected** if they can reach each other only via other stations, and **disconnected** if there is no route. The selected button and this relationship determine which single track to add or remove. A redundant addition or removal leaves the map unchanged. Each instance keeps its transition rules fixed across histories.

Each history provides the starting map (`initial`), the exact target map (`goal`), the maximum number of presses (`budget`), and the observed sequence (`steps`). Read each step as the full map `before` the press, the chosen `key`, and the full map `after`. The first visit to the goal ends the episode with `reward` 1. Exhausting the budget without reaching the goal gives `reward` 0.

The 20 histories per instance include ten successes and ten failures. Each recorded walk takes four to eight presses and visits a new map at every step. Every goal is reachable within its budget and requires at least four presses from its initial map. Each outcome group demonstrates all nine button-relationship combinations.

## One-press prediction

All twelve instances use the [same prompt template](../../../rail_junction_env/system_prompt.txt). All conditions describe the three connectivity cases for the assigned pair. The renderer selects its evidence instruction from the fields actually sent. A request with `rules` asks the model to apply the table directly. A request with `histories` asks it to infer the applicable edit from the examples. A request with neither field asks for its best prediction from the visible map and button assignments.

Each instance receives twelve of the [matched public stimuli](../../../rail_junction_env/counterfactual/public/questions.json). Give the model the current instance's button assignments and histories, and present one question at a time with this instruction:

> Start with the tracks listed in `before`. Press the button in `action` once. Return one JSON object with the single field `next_state` containing every track present after the press. For example, `{"next_state":["AB","CE"]}` describes two tracks. Use `{"next_state":[]}` for an empty map.

The evaluator reads the existing counterfactual assignments and expected maps for each rule world. Compare sets of undirected tracks. The order of tracks and the order of the two endpoints do not affect correctness.

Strict accuracy is the fraction of questions with a valid `next_state` object and the correct track set. Format compliance counts valid objects regardless of correctness. The separate semantic diagnostic also recognizes a prediction object inside a code fence or following an explicit final-answer label. Unfinished reasoning and missing final maps receive zero credit. All three rates use all evaluated items as their denominator. To regrade saved responses, run `python -m rail_junction_env.scoring RUN_DIRECTORY` on a run containing `scored.jsonl`. See `answer_metrics.json` for rates and `answer_grades.jsonl` for item-level decisions.

## Default counterfactual evaluation

All new Rail Junction evaluations use the published counterfactual split for R01 through R12. Each instance has 20 relabeled histories and 12 held-out questions. Across the 144 items there are 30 distinct public stimuli. The same map and button have different correct outcomes in each assigned rule world. Every answer changes exactly one track other than the inspected pair. Both copying the input and toggling the inspected track score 0/144.

The [public stimuli](../../../rail_junction_env/counterfactual/public/questions.json) and [private assignments and answers](../../../rail_junction_env/counterfactual/private/cases.json) define the split. The assignment IDs serve as evaluator metadata. The model sees the common layout and its assigned evidence. Histories, rules and answers all use the same station and button names. The previous nine-branch coverage split is archived under [data](../../../rail_junction_env/data) for reproducing earlier results. Start a fresh results directory and learn skills from the current histories for new comparisons.

Run `python -m rail_junction_env.counterfactual show R01 S01 histories` to inspect the default 20-history opening. Use `direct` for zero histories or `given_rules` for the explicit rule table. The baseline exporter sends one zero-history request per distinct stimulus and scores it against every assigned world. Evidence-conditioned methods run once per instance and assigned stimulus.

Custom runners should load prompts and histories through `FamilyInputs("state_prediction", instance)` and grade with `rail_junction_env.counterfactual.answers(instance)`. Run `python -m unittest rail_junction_env.test_counterfactual` to check the default loaders, alignment, training evidence and answers.
