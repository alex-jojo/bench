# Predict a State-Dependent Track Edit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given a pre-press map (`before`), a button (`action`), and its assigned pair (`inspection_pairs`), predict the complete set of undirected tracks after one press.

## Possible Strategies
Classify the assigned pair on the original map, then look up the edit for that button and relationship in same-instance evidence. Keep classification and edit selection separate: the assigned pair determines which rule applies, but the rule can edit a different track.

## Retrieved Lessons
The retrieved skill `predict-r01-track-button-press` records these R01 rules:

- K1 inspects AB: direct → remove AB; indirect → remove CD; disconnected → add AE.
- K2 inspects CD: direct → remove AC; indirect → add AD; disconnected → add BC.
- K3 inspects BE: direct → remove BE; indirect → remove DE; disconnected → add BE. The indirect rule is supported by H08 press 2, H14 press 2, and H16 press 2.

When deriving rules from other same-instance records, classify each pair on the map immediately before its recorded press. Compare the two maps as undirected sets: a track present only afterward was added, and a track present only beforehand was removed. Both successful and failed attempts can contain useful transitions; the score alone does not identify an edit.

## Execution Checklist
1. Normalize track labels so reversed endpoints represent the same track, and look up the button’s assigned pair.
2. If the assigned track is present in `before`, classify the pair as **direct**, even if an alternate route exists. If it is absent, check whether a route connects the stations: classify them as **indirect** if reachable, otherwise **disconnected**.
3. Select the supported edit for this instance, button, and relationship. Apply it once to a copy of `before`: addition makes the target present; removal makes it absent.
4. Verify the target’s final membership and check that every other track retains its original membership. Return the complete resulting track set, not just the changed track.
5. For the supplied map, K3 inspects BE. BE is absent, but B–C–E is a route, so the pair is indirect. The retrieved R01 rule removes DE, leaving AB, AD, BC, BD, CE.

## Cautions
Do not treat a button as a fixed toggle or classify its pair on the post-press map. Adding an existing track or removing an absent track can leave the map unchanged, so an unchanged transition alone does not identify the edit. Do not transfer R01 rules to a different instance merely because it uses the same button labels or inspection pairs. If same-instance evidence does not determine the resulting map, identify the missing rule rather than guessing.

Current observations and environment feedback always override this skill.