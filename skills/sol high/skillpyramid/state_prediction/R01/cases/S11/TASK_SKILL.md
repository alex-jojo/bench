# Predict the Track Map After One Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given a map of undirected tracks among stations A through E and one requested button, predict the full map after that press.

## Possible Strategies
Classify the button’s assigned pair on the original map, then use the button and relationship together to select one edit. Use the R01 rules only when they apply to the current instance. If the rule is not established, look for recorded transitions from the same instance and compare their before and after maps.

## Retrieved Lessons
The supplied `predict-r01-track-button-press` skill documents all nine R01 cases:

- **K1 inspects AB:** Direct — remove AB; indirect — remove CD; disconnected — add AE.
- **K2 inspects CD:** Direct — remove AC; indirect — add AD; disconnected — add BC.
- **K3 inspects BE:** Direct — remove BE; indirect — remove DE; disconnected — add BE.

Both successful and failed attempts can supply transition evidence. A track present only afterward identifies an addition; a track present only beforehand identifies a removal. The attempt score describes goal attainment within budget, not which edit occurred.

## Execution Checklist
1. Read the `before` track list, `action` button, and `inspection_pairs` mapping. Normalize reversed labels to the same track, so AB and BA count as one.
2. Classify the assigned pair on `before`. If its own track exists, classify it as **direct**, even if another route exists. Otherwise, check reachability through other stations: a route makes it **indirect**; no route makes it **disconnected**.
3. Select the edit supported for that exact button and relationship. If the evidence leaves multiple possibilities, check whether they all produce the same map. If the resulting map is not uniquely supported, state the known relationship and what evidence is missing.
4. Apply the edit once to a copy of `before`. An addition makes its target present; a removal makes its target absent. Verify the target’s final membership and confirm that every other track is unchanged. Return the complete resulting track set, not just the edited track.

For the supplied observation, K1 inspects AB. AB is absent, but A–C–B connects the pair, so it is indirect. The retrieved R01 rule identifies removal of CD, leaving **AC, AD, BC, BD, CE, DE**.

## Cautions
The inspected pair need not be the edited track, and a button is not a toggle. Adding an already-present track or removing an already-absent track leaves the map unchanged, so an unchanged transition alone does not identify the edit. Matching button labels or inspection pairs alone does not establish that two instances share the same rules.

Current observations and environment feedback always override this skill.