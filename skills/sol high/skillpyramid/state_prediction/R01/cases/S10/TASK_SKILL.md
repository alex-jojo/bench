# Predict the Track Map After One Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given the complete pre-press track set, the selected button, and its assigned station pair, predict the complete post-press track set. Tracks are undirected: AB and BA are the same edge.

## Possible Strategies
Classify the assigned pair on the pre-press map, then use the rule for that button and relationship. If no rule is established, compare same-instance transitions to narrow the possible edits. Return a definite map only if all edits still consistent with the evidence produce the same result.

## Retrieved Lessons
The retrieved skill `predict-r01-track-button-press` supplies these observed R01 rules:

- **K1 inspects AB:** Direct removes AB; indirect removes CD; disconnected adds AE.
- **K2 inspects CD:** Direct removes AC; indirect adds AD; disconnected adds BC.
- **K3 inspects BE:** Direct removes BE; indirect removes DE; disconnected adds BE.

A recorded transition with exactly one changed track identifies the edit: a track present only afterward was added, and a track present only beforehand was removed. Attempts scored 0 can still provide valid transition evidence. The score itself says only whether the goal was reached within budget.

## Execution Checklist
1. Read the pre-press map, selected button, and inspection-pair mapping. Normalize each track to a single endpoint order and discard duplicates.
2. Check whether the assigned pair is itself a track. If so, classify it as **direct**, even if another route exists. Otherwise, check whether either station can be reached from the other through existing tracks. Classify the pair as **indirect** if reachable and **disconnected** if not.
3. Select the edit using both the button and the pre-press relationship. Use the R01 lookup only when supported by the instance context; otherwise use matching transition evidence from the current instance.
4. Make the target track present for an addition or absent for a removal. Verify that every other track retains its original membership. Return the full resulting set, not just the edited track. If multiple resulting maps remain possible, identify the missing evidence rather than guessing.

For the supplied observation, CD is absent but C–B–D is a route. The retrieved R01 rule for indirect K2 adds AD, yielding **AC, AD, AE, BC, BD, BE, CE, DE**.

## Cautions
The assigned pair selects the rule; it need not be the edited track. A button is not a simple toggle. Adding a track that is already present or removing one that is already absent leaves the map unchanged, so an unchanged map alone does not identify the edit. Do not transfer an edit rule to another instance without evidence.

Current observations and environment feedback always override this skill.