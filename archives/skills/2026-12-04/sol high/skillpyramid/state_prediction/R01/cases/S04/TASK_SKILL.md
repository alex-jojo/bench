# Predict One R01 Track-Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given the `before` map, the button in `action`, and the `inspection_pairs` mapping, predict the complete set of undirected tracks after one press.

## Possible Strategies
Classify the assigned pair on the pre-press map, then look up the edit using both the button and the relationship. The inspected pair determines which rule applies, not necessarily which track changes.

## Retrieved Lessons
The retrieved `predict-r01-track-button-press` skill supplies the following observed rules for this instance:

- **K1 inspects AB:** direct → remove AB; indirect → remove CD; disconnected → add AE.
- **K2 inspects CD:** direct → remove AC; indirect → add AD; disconnected → add BC.
- **K3 inspects BE:** direct → remove BE; indirect → remove DE; disconnected → add BE.

When checking a recorded transition, compare the before and after maps as sets. A newly present track identifies an addition; a newly absent track identifies a removal. A binary attempt score measures whether the goal was reached within budget, not what any individual press did.

## Execution Checklist
1. Normalize each track to one endpoint order so AB and BA count as the same track. Keep all five stations, A through E, in the graph, including isolated stations.
2. Resolve the button’s assigned pair. If its track is present in `before`, classify it as **direct**, even if another route exists. Otherwise, check whether the endpoints are connected through other stations: a route means **indirect**; no route means **disconnected**.
3. Use the matching rule to predict the target track’s membership: present for an addition, absent for a removal. Preserve every other track from `before`.
4. Verify the target’s membership and return the complete resulting track set, not just the edit. For the supplied case, CD is present, so K2 selects removal of AC. The resulting tracks are AB, AD, BD, BE, CD, and DE.

## Cautions
An addition or removal is not a toggle. Adding a present track or removing an absent track leaves the map unchanged, so an unchanged transition alone does not identify the edit. Do not transfer these rules to another instance without evidence. If the available evidence permits different resulting maps, identify the uncertainty rather than guessing.

Current observations and environment feedback always override this skill.