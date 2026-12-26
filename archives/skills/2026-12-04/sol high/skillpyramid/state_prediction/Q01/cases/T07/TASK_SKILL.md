# Predict a Queue Transition by Key and Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next front-to-back order of six distinct cards without spending an action to test the prediction.

## Possible Strategies
Use the selected key’s inspection color to find both matching cards in the current queue. Classify their positions, then apply a rule supported by records from the same instance, key, and case. If multiple supported rules give the same order for this layout, report that order without claiming the general rule is settled. If they give different orders, report the competing predictions and what remains uncertain.

## Retrieved Lessons
The Q01 records in q01-queue-state-prediction-by-key-and-case support swapping just the two red cards for K1 / BOTH_LEFT. H04 covers red positions (1,2) and (2,3), and H02 and H11 cover (1,3). The swapped slots follow the red cards, so reversing the left half or always swapping a fixed pair of slots does not fit the evidence.

## Execution Checklist
1. Read the instance, selected key, and six card IDs in front-to-back order. Check the inspection map: K1 inspects red, K2 blue, and K3 green.
2. Number the input slots 1–6. For the selected color, classify both cards in slots 1–3 as BOTH_LEFT, both in slots 4–6 as BOTH_RIGHT, and one in each half as SPLIT. Check the stated case against the actual positions.
3. For Q01 K1 / BOTH_LEFT, exchange the two full red IDs and leave every other slot fixed. For other key/case combinations, require matching evidence rather than extending this swap rule.
4. Verify that each original ID appears exactly once and that the changes match the supported rule. Return the selected key, case, and exact predicted queue.
5. For the supplied queue, B52 R1 R94 G57 B96 G7, the reds occupy slots 2 and 3. The verified K1 / BOTH_LEFT prediction is **B52 R94 R1 G57 B96 G7**.

## Cautions
The position case selects a rule; it does not reveal the rearrangement on its own. Numeric suffixes distinguish cards but do not affect the rule, so matching colors alone is not enough to verify the output. Recompute the case from the current queue for each new transition. No executable action is supplied here; verify the prediction before using the single submission.

Current observations and environment feedback always override this skill.