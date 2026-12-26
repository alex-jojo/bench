# Predict a Queue Transition by Key and Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the front-to-back order of all six card IDs after one specified key press, without using the submission as a probe.

## Possible Strategies
Separate case classification from rule selection. First use the key’s inspection color and the pre-press queue to locate the two matching cards. Then consult records for the same instance, key, and case. If plausible rules differ in general but produce the same order for the current positions, give that shared prediction. If they disagree on the current positions, report the competing predictions and the evidence needed to distinguish them.

## Retrieved Lessons
The Q01 evidence from q01-queue-state-prediction-by-key-and-case supports the following rules and qualifications. All positions refer to the pre-press queue. A move preserves the relative order of the other five cards; a swap leaves the other four positions fixed.

- **K1 (red):** For BOTH_LEFT, swap the reds; all three position pairs were observed. For BOTH_RIGHT with reds at (4,5) or (4,6), move position 4 to the back, giving the old positions in order 1, 2, 3, 5, 6, 4. Both a left rotation of the right half and a move of the earlier red fit these records, but they disagree for the untested pair (5,6). For SPLIT, the supported rule is to move the right-half red to the front; each right-half source position was observed.
- **K2 (blue):** For BOTH_LEFT, the records support moving the later blue to the back, but (1,3) is untested. For BOTH_RIGHT, move position 4 to the front on the recorded pairs (4,5) and (4,6); moving the earlier blue also fits, and the two rules disagree at (5,6). For SPLIT, the records support swapping the blues, but (1,4) is untested.
- **K3 (green):** For BOTH_LEFT, move position 1 to the back on the recorded pairs (1,2) and (1,3). Moving the earlier green also fits, but differs at (2,3). For BOTH_RIGHT, swap the greens; all three position pairs were observed. For SPLIT, move the right-half green to the back when it is at position 4 or 5. An unchanged queue at position 6 is a prediction, not an observed result.

## Execution Checklist
1. Read the current queue and inspection map. Locate both cards of the selected color. Classify them as BOTH_LEFT if both are in positions 1–3, BOTH_RIGHT if both are in 4–6, or SPLIT otherwise. Recompute the case from the current queue for each prediction.
2. Check the exact position pair against the matching evidence. For T12, K1 inspects red. R74 and R57 occupy positions 4 and 5, so the case is BOTH_RIGHT and both supported interpretations put R74 at the back.
3. Apply the rearrangement to the full IDs. Verify that all six original IDs appear exactly once and that the other cards retain the required order. For T12, the verified prediction is **B51 G39 B42 R57 G15 R74**.
4. Use the single submission only after checking the exact order. If feedback contradicts the prediction, retain the exact before-and-after queues and revise the rule hypothesis.

## Cautions
A case label selects the rule but does not specify its effect. Do not transfer a rule across keys, cases, or instances without evidence. Card digits do not determine behavior, but they matter when verifying exact order. If tracking a live attempt, an unchanged press still costs one action, and a target match requires the exact ID order, not just the color pattern.

Current observations and environment feedback always override this skill.