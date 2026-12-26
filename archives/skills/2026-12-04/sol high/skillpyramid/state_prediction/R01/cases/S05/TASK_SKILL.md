# Predict a State-Dependent Track Edit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given the original track map, the selected button, and its assigned inspection pair, predict the full set of undirected tracks after one press.

## Possible Strategies
Separate relationship classification from edit selection. Classify the assigned pair on the original map, then use the button and relationship together to select a supported edit. If multiple edits remain possible, check whether they all yield the same complete map.

## Retrieved Lessons
The retrieved R01 skill documents these edits. Use them only for R01 or where evidence from the current instance confirms the relevant rule.

- **K1 inspects AB:** Direct → remove AB; indirect → remove CD; disconnected → add AE.
- **K2 inspects CD:** Direct → remove AC; indirect → add AD; disconnected → add BC.
- **K3 inspects BE:** Direct → remove BE; indirect → remove DE; disconnected → add BE.

When learning rules from recorded attempts, compare the maps immediately before and after each press as undirected sets. A single newly present track identifies an addition; a single newly absent track identifies a removal. Both successful and failed attempts can supply transition evidence. The score alone tells you only whether the goal was reached within budget.

## Execution Checklist
1. Read `before`, `action`, and `inspection_pairs`. Normalize each track to a single endpoint order so AB and BA count once.
2. Look up the selected button’s pair. If the pair’s track is present, classify it as **direct**, even if an alternate route exists. Otherwise, check reachability through the other stations: classify it as **indirect** if a route exists and **disconnected** if none does.
3. Select the edit supported for that button and pre-press relationship in the current instance. Apply it once: an addition makes its target present, and a removal makes its target absent.
4. Verify that every non-target track has its original membership. Return the complete resulting set, not just the changed track. If the evidence does not determine a unique map, state the known relationship and what remains unknown.
5. For the supplied map, BE is absent but B–A–E connects the pair, so K3’s case is **indirect**. If the R01 rule applies, DE is removed and the complete result is **AB, AC, AD, AE, BC, CE**. The route establishes the relationship, not the edit.

## Cautions
The inspected pair need not be the edit target, and a button is not a toggle. Adding a present track or removing an absent one leaves the map unchanged; an unchanged transition alone does not identify the edit. Matching button names and inspection pairs do not establish that two instances share the same rules.

Current observations and environment feedback always override this skill.