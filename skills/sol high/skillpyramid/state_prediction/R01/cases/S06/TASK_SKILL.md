# Predict One R01 Track-Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given the `before` track set, the button in `action`, and the `inspection_pairs` mapping, predict the full set of undirected tracks after one press.

## Possible Strategies
Classify the assigned pair on the original map, then use the button and relationship together to look up the instance-specific edit. Apply the edit to a copy of `before` so that every other track stays unchanged.

## Retrieved Lessons
The retrieved `predict-r01-track-button-press` skill supplies these R01 rules:

- **K1 inspects AB:** Direct → remove AB; indirect → remove CD; disconnected → add AE.
- **K2 inspects CD:** Direct → remove AC; indirect → add AD; disconnected → add BC.
- **K3 inspects BE:** Direct → remove BE; indirect → remove DE; disconnected → add BE.

When checking rules against recorded transitions, compare consecutive maps as undirected sets: tracks present only afterward are additions; tracks present only beforehand are removals. Both successful and failed attempts can provide transition evidence. The attempt score says only whether the goal was reached within budget.

## Execution Checklist
1. Normalize each track to alphabetical endpoint order and remove duplicates. Look up the button’s assigned pair in `inspection_pairs`.
2. Classify the pair on `before`. If its track exists, it is **direct**, even if another route exists. Otherwise, follow tracks from one endpoint: if the other endpoint is reachable, the pair is **indirect**; if not, it is **disconnected**.
3. Select the edit supported by evidence for that button and relationship in the current instance. An addition makes the target present; a removal makes it absent. Apply the edit once.
4. Verify the target’s resulting presence or absence and check that every other track retains its original membership. Return the complete resulting set, with each track listed once. If the edit is not established, state the relationship and identify the missing rule rather than guessing.

For example, with K2 and tracks AB, AC, AE, BD, CE, and DE, CD is absent but C–E–D connects the pair. The R01 indirect rule adds AD, yielding AB, AC, AD, AE, BD, CE, and DE.

## Cautions
The inspected pair selects the rule; it need not be the edited track. Do not assume a button always makes the same edit or toggles its assigned pair. Adding an existing track or removing an absent one leaves the map unchanged, so an unchanged transition does not uniquely identify the edit. Matching button labels or inspection pairs alone does not establish that another instance uses the R01 rules.

Current observations and environment feedback always override this skill.