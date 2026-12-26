# Predict the Track Map After One Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given a pre-press map, a button, and its assigned inspection pair, predict the complete set of undirected tracks after one press.

## Possible Strategies
Check whether the inspected pair has a direct track before testing for a route through other stations. Use the button and the resulting relationship together to select the edit. The inspected pair determines which rule applies, not which track changes.

## Retrieved Lessons
The supplied `predict-r01-track-button-press` skill establishes these edits for R01:

- **K1 inspects AB:** Direct → remove AB; indirect → remove CD; disconnected → add AE.
- **K2 inspects CD:** Direct → remove AC; indirect → add AD; disconnected → add BC.
- **K3 inspects BE:** Direct → remove BE; indirect → remove DE; disconnected → add BE.

When checking transition evidence, compare consecutive maps as sets of undirected tracks. A single newly present track identifies an addition; a single newly absent track identifies a removal. Both successful and failed attempts can supply transition evidence. The attempt score alone indicates whether the goal was reached within budget, not which edit was selected.

## Execution Checklist
1. Read the `before` track set and the button in `action`. Treat reversed labels such as AB and BA as one track. Find the assigned pair in `inspection_pairs`.
2. Classify the pair on `before`. If its track is present, it is **direct**, even if an alternate route exists. If the track is absent but a route connects the stations, it is **indirect**. If no route connects them, it is **disconnected**.
3. Select the edit supported by same-instance evidence for that button and relationship. If the rule is missing, identify the missing case rather than guessing.
4. Apply the selected edit once to a copy of the input set: an addition makes the target present, and a removal makes it absent. Verify that every other track has the same membership as before. Return the complete resulting set, not just the edit.

For the supplied map, CD is absent but C–B–D connects the pair. The R01 K2 indirect rule adds AD, so the complete result is **AB, AC, AD, BC, BD, CE, DE**.

## Cautions
Do not classify the pair on the predicted map, assume a button toggles its assigned track, or carry the R01 edit rules to another instance without evidence. Adding an already present track or removing an already absent one can leave the map unchanged. An unchanged map alone does not identify the selected edit.

Current observations and environment feedback always override this skill.