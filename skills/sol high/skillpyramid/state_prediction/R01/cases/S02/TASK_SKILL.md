# Predict One R01 Track-Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given a before-map, a button, and its assigned station pair, predict the complete set of undirected tracks after one press.

## Possible Strategies
Classify the assigned pair on the before-map, then use the button and relationship together to select an edit. If the instance differs from R01, use its own rules or recorded transitions. If more than one resulting map remains possible, identify the missing evidence rather than guessing.

## Retrieved Lessons
The retrieved `predict-r01-track-button-press` skill supplies the following R01 rules from recorded transitions:

- **K1 inspects AB:** Direct → remove AB; indirect → remove CD; disconnected → add AE.
- **K2 inspects CD:** Direct → remove AC; indirect → add AD; disconnected → add BC.
- **K3 inspects BE:** Direct → remove BE; indirect → remove DE; disconnected → add BE.

To verify an edit from recorded transitions, compare consecutive maps as undirected sets. A track present only afterward was added; a track present only beforehand was removed. Both successful and unsuccessful attempts can provide transition evidence. The attempt score alone indicates whether the goal was reached within budget, not which edit occurred.

## Execution Checklist
1. Read `before`, `action`, and `inspection_pairs`. Treat reversed labels such as AB and BA as the same track.
2. Classify the assigned pair **before** the press. If its track exists, it is direct, even if another route exists. Otherwise, it is indirect if any route connects the stations, and disconnected if none does.
3. Select the edit for that button and relationship. Make the target track present for an addition or absent for a removal. Preserve every other track.
4. Verify the target's membership and return the complete resulting track set with each track listed once. For the supplied map, CD is present, so K2 selects the R01 direct rule and removes AC. The resulting tracks are AB, AD, BD, BE, CD, and CE.

## Cautions
The inspected pair determines the relationship, not necessarily the edit target. Do not treat a button as toggling its assigned track or as having the same effect in every state. An addition to an already-present track or removal of an absent track leaves the map unchanged; that observation alone does not identify the selected edit. Do not transfer the R01 rules to another instance without evidence.

Current observations and environment feedback always override this skill.