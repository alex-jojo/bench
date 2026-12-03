# Queue Transition Prediction by Key and Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact front-to-back order of six distinct cards after one specified key press, without executing the press.

## Possible Strategies
Classify the selected key using the queue before the press, then apply the rearrangement supported by evidence from the same instance, key, and case. If multiple candidate rules fit the records and all predict the same order for the current layout, use that order without claiming the underlying rule is settled. If they predict different orders, identify the unresolved alternatives.

## Retrieved Lessons
The Q01 records summarized in q01-queue-state-prediction-by-key-and-case support swapping the two green cards for K3 in BOTH_RIGHT. All three possible right-half green pairs were observed: slots 4 and 5 (H01 and H12), 4 and 6 (H04 and H20), and 5 and 6 (H08). The swap follows the green cards, not a fixed pair of slots. Every other card stays in its original slot.

## Execution Checklist
1. Confirm the instance, selected key, and current front-to-back queue. Read the inspection-color map: in Q01, K1 inspects red, K2 blue, and K3 green.
2. Locate both cards of the inspected color. Use BOTH_LEFT if both are in slots 1–3, BOTH_RIGHT if both are in slots 4–6, and SPLIT otherwise. Verify any stated case against the queue.
3. Apply the supported rearrangement to the full card IDs. For Q01 K3/BOTH_RIGHT, exchange only the two green IDs.
4. Before using the one-submission budget, verify that every original ID appears exactly once and that every slot outside the swap is unchanged. Return the exact predicted order, not just the color sequence.

For T01, G28 and G26 occupy slots 4 and 5, so the predicted queue is **B87 R27 B53 G26 G28 R85**.

## Cautions
The case selects a rule but does not reveal it. Do not transfer a rule across instances, keys, or cases, or assume that an untested layout behaves like a recorded one. Card digits distinguish IDs but do not affect the rearrangement. No environment action is supplied for this prediction task; in a live attempt, even a press that leaves the queue unchanged counts against the budget.

Current observations and environment feedback always override this skill.