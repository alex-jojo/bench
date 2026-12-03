# Predict the Track Map After One Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given a track map (`before`), a button (`action`), and the assigned inspection pairs, predict the complete set of tracks after one press. Treat tracks as undirected: AB and BA are the same track.

## Possible Strategies
Classify the assigned pair on the pre-press map, then use the button and that relationship together to select the edit. If no matching lookup is available, compare recorded before-and-after maps from the same instance. If the evidence permits multiple resulting maps, identify the missing information rather than guessing.

## Retrieved Lessons
The `predict-r01-track-button-press` skill supplies these observed edits for R01 only:

- **K1 inspects AB:** direct → remove AB; indirect → remove CD; disconnected → add AE.
- **K2 inspects CD:** direct → remove AC; indirect → add AD; disconnected → add BC.
- **K3 inspects BE:** direct → remove BE; indirect → remove DE; disconnected → add BE.

In recorded transitions, a single newly present track identifies an addition, and a single newly absent track identifies a removal. Classify the inspected pair on the map immediately before each recorded press. Both successful and failed attempts can supply transition evidence: the score reports whether the goal was reached within budget, not which edit occurred.

## Execution Checklist
1. Normalize each track to one endpoint order, deduplicate the tracks, and look up the button’s assigned pair.
2. Classify the pair on `before`. If the pair’s own track is present, it is **direct**, even if another route exists. Otherwise, check whether a route connects the stations: if one exists, the pair is **indirect**; if none exists, it is **disconnected**.
3. Select the supported edit for that button and relationship. An addition makes the target present; a removal makes it absent. Preserve every other track.
4. Verify that the target has the required presence or absence and that every non-target track has the same membership as before. Return the complete resulting track set, not just the changed track.
5. For the supplied case, CD is present, so K2 selects the direct-case removal of AC. The complete result is **AB, AD, BD, BE, CD, CE, DE**.

## Cautions
The inspected pair is not necessarily the edit target, and a button can select different edits in different states. An addition of an already-present track or removal of an absent track leaves the map unchanged; that observation alone does not identify the edit. Do not transfer the R01 lookup to another instance without supporting evidence.

Current observations and environment feedback always override this skill.