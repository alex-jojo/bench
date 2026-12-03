# Predict the Track Map After One Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given the pre-press track map, the selected button, and its assigned station pair, predict the complete set of tracks after one press.

## Possible Strategies
Treat the map as an undirected graph. Classify the assigned pair on the original map, then use the button and relationship together to select the instance-specific edit. Apply that edit to a copy of the original map, preserving all other tracks.

## Retrieved Lessons
The retrieved R01 skill supplies all nine edit rules:

- **K1 inspects AB:** direct → remove AB; indirect → remove CD; disconnected → add AE.
- **K2 inspects CD:** direct → remove AC; indirect → add AD; disconnected → add BC.
- **K3 inspects BE:** direct → remove BE; indirect → remove DE; disconnected → add BE.

When checking recorded transitions, compare consecutive maps as undirected sets. Tracks present only afterward are additions; tracks present only beforehand are removals. Both successful and failed attempts can supply transition evidence. The attempt score indicates whether the goal was reached within budget, not which edit occurred.

## Execution Checklist
1. Read the pre-press map, the selected button, and its assigned pair. Normalize each track to a consistent endpoint order so AB and BA count once.
2. Classify the assigned pair **before** any edit. If its track is present, classify it as **direct**, even if there is another route. If its track is absent but a path connects the stations, classify it as **indirect**. If no path connects them, classify it as **disconnected**.
3. Look up the rule supported for the current instance. Make the target track present for an addition or absent for a removal. Apply only that edit.
4. Verify the target's final membership and check that every other track retains its original membership. Return the complete resulting track set, with each track listed once.
5. For the supplied R01 case, CD is present, so K2 selects its direct rule and removes AC. The complete result is AB, AD, AE, BD, CD, CE.

## Cautions
The inspected pair is not necessarily the edited track. An edit sets presence or absence; it does not toggle the track. An addition to a present track or a removal of an absent track leaves the map unchanged, so an unchanged map alone does not identify the edit. Do not transfer R01 rules to another instance without evidence. If the relevant rule is missing or the evidence conflicts, identify the unresolved button–relationship rule rather than guessing a map.

Current observations and environment feedback always override this skill.