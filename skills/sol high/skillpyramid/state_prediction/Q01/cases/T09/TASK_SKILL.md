# Predict a Queue Transition by Key and Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact front-to-back order of all six card IDs after the requested key is applied, without spending a press to test the prediction.

## Possible Strategies
Classify the key’s case from the pre-press queue. Look for recorded transitions from the same instance, key, and case, prioritizing examples with the same inspected-card positions. Track full card IDs to see which cards moved and which stayed fixed. If several rules fit the evidence, check whether they give the same result on the current layout. If they disagree, distinguish the verified case from the unresolved prediction.

## Retrieved Lessons
The skill q01-queue-state-prediction-by-key-and-case records that K3 in Q01 swaps the two green cards in BOTH_RIGHT, leaving the other four cards fixed. The swap was observed with greens in slots 4 and 5 (H01, H12), 4 and 6 (H04, H20), and 5 and 6 (H08). A right-half reversal gives the same result for slots 4 and 6, but it does not fit the other recorded pairs.

## Execution Checklist
1. Read the current queue, instance, requested key, and inspection color. In Q01, K1 inspects red, K2 blue, and K3 green. Use the digits to distinguish cards, not to infer their behavior.
2. Number the pre-press slots 1–6 from front to back. Locate both cards of the inspected color: both in 1–3 means BOTH_LEFT, both in 4–6 means BOTH_RIGHT, and one in each half means SPLIT. Check any supplied case label against the actual positions.
3. Apply the evidence-supported rearrangement to the full card IDs. In T09, K3 inspects G12 and G58 at slots 4 and 6, confirming BOTH_RIGHT. Swap those two IDs and keep slots 1, 2, 3, and 5 fixed. The predicted order is **B34 B66 R64 G58 R53 G12**.
4. Before using the single submission, verify that all six original IDs appear exactly once, both greens occupy each other’s original slots, and the other four IDs remain in place. The empty action space supplies no executable press or submission format.

## Cautions
Do not transfer a rule to a different instance, key, or case without evidence. Recompute the case from the latest queue for each new prediction, even when the key repeats. Matching colors alone is not enough to verify the output. Avoid exploratory presses: even an unchanged queue costs one action.

Current observations and environment feedback always override this skill.