# Queue Transition Prediction by Key and Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact front-to-back queue after one specified press without performing the press or spending a submission on a probe.

## Possible Strategies
Use the pre-press queue to locate the two cards inspected by the selected key. Classify their positions, then match the instance, key, case, and slot pair against recorded evidence. Prefer evidence for the exact pair over an extrapolation from other layouts. Apply the supported rearrangement to the full card IDs, not just their colors.

## Retrieved Lessons
The recorded Q01 evidence in q01-queue-state-prediction-by-key-and-case distinguishes swaps from moves. A swap exchanges two cards and leaves all other slots fixed. A move removes one card and inserts it at the specified end, preserving the relative order of the other five. All slot numbers refer to the queue before the press.

- **K2, blue:** For **SPLIT**, swap the two blue cards. This was observed at (1,5), (1,6), (2,4), (2,5), (2,6), (3,4), (3,5), and (3,6). Because both source slots vary across these records, the evidence supports a color-based swap, not a fixed slot swap. The pair (1,4) is untested. At the recorded pair (2,5), the old slots appear in order 1, 5, 3, 4, 2, 6. For **BOTH_LEFT**, moving the later blue to the back fits (1,2) and (2,3); (1,3) is untested. For **BOTH_RIGHT**, move slot 4 to the front at (4,5) or (4,6). Moving slot 4 and moving the earlier blue are both consistent with those records but disagree at (5,6).
- **K1, red:** For **BOTH_LEFT**, swap the two reds; all three pairs were observed. For **BOTH_RIGHT**, move slot 4 to the back at (4,5) or (4,6); a right-half rotation and moving the earlier red disagree at the untested pair (5,6). For **SPLIT**, moving the right-half red to the front fits observations with the right red in each of slots 4, 5, and 6.
- **K3, green:** For **BOTH_LEFT**, move slot 1 to the back at (1,2) or (1,3); a full-queue left rotation and moving the earlier green disagree at the untested pair (2,3). For **BOTH_RIGHT**, swap the two greens; all three pairs were observed. For **SPLIT**, moving the right-half green to the back fits observations from slots 4 and 5. The same rule predicts no change from slot 6, but that layout is untested.

## Execution Checklist
1. Read the current order, instance ID, selected key, inspection-color map, and submission budget. Confirm six distinct IDs, with two cards of each color.
2. Locate both inspected cards. Independently check the stated case: **BOTH_LEFT** means both in slots 1–3, **BOTH_RIGHT** means both in slots 4–6, and **SPLIT** means one in each half.
3. Select evidence for that instance, key, case, and pair. If the exact pair is untested, check whether the evidence-compatible rules agree on the current queue. If they disagree, distinguish the competing predictions from a verified result.
4. Write the predicted order separately and check all six slots. Confirm that each original ID appears exactly once. For a swap, verify that the other four slots are unchanged; for a move, verify that the other five IDs retain their relative order.
5. Return the verified front-to-back order as the prediction. With a one-submission budget, resolve the case and check the exact IDs before committing the answer.

## Cautions
Card digits distinguish IDs but do not affect the rule; matching only the color sequence can conceal an incorrect swap. Never carry a case forward from a prior queue or transfer a rule across keys, cases, or instances without evidence. An untested layout does not establish a no-op, and an actual no-op still costs a press. The empty action space provides no executable command.

Current observations and environment feedback always override this skill.