# Predict a Queue Transition by Key and Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the front-to-back order after one specified key press. Keep all six original card IDs exactly once; matching the color sequence alone is not enough.

## Possible Strategies
First classify the inspected color using the pre-press queue. Then use evidence for the same instance, key, and case to identify the rearrangement. If multiple supported rules produce the same next queue, give that order without claiming the rule is uniquely identified. If they produce different orders, identify the uncertainty.

## Retrieved Lessons
The recorded Q01 transitions support the rules below. A swap changes only the two selected slots. A move preserves the relative order of the other five cards. All slot numbers refer to the pre-press queue.

- **K1 (red):** BOTH_LEFT swaps the two reds; all three left-half pairs were observed. BOTH_RIGHT moves slot 4 to the back on observed layouts, but with reds in slots 5 and 6 it is unclear whether to move slot 4 or the earlier red. SPLIT moves the right-half red to the front; each right-half source slot was observed.
- **K2 (blue):** BOTH_LEFT moves the later blue to the back on observed layouts; pair (1, 3) is untested. BOTH_RIGHT moves slot 4 to the front on observed layouts, but with blues in slots 5 and 6 it is unclear whether to move slot 4 or the earlier blue. SPLIT swaps the two blues on observed layouts; pair (1, 4) is untested.
- **K3 (green):** BOTH_LEFT moves slot 1 to the back on observed layouts, but with greens in slots 2 and 3 it is unclear whether to move slot 1 or the earlier green. BOTH_RIGHT swaps the two greens; all three right-half pairs were observed. SPLIT moves the right-half green to the back on observed layouts. This predicts no change when that green is already in slot 6, but that layout is untested.

## Execution Checklist
1. Read the instance ID, the six full card IDs in front-to-back order, and the specified key. Use the current inspection-color map.
2. Locate both cards of the inspected color. If both are in slots 1–3, use BOTH_LEFT; if both are in slots 4–6, use BOTH_RIGHT; otherwise use SPLIT. Check any stated case against the actual queue.
3. Select the matching same-instance rule and check whether untested positions affect the prediction. Treat agreement on an observed layout as evidence for that output, not proof of a universal rule.
4. Apply the rearrangement to the full IDs. Verify that each ID appears exactly once and that unaffected slots or relative order are preserved as appropriate.
5. Return the exact predicted order, with the case or any material uncertainty if the response format permits. For Q01/T06, K1 inspects the reds in slots 1 and 3. Swapping only those slots gives **R5 B27 R78 G83 B43 G55**.

## Cautions
The public case definitions do not specify the rearrangement. Do not transfer a rule across keys, cases, or instances without evidence. In particular, K1 BOTH_LEFT swaps the reds, not the whole left half. Recompute the case from the current queue for every new prediction. An unchanged queue can still cost one action. With an empty action space and a one-submission budget, verify the prediction before submitting rather than relying on trial presses or retries.

Current observations and environment feedback always override this skill.