# Predict a Queue Transition by Key and Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact front-to-back order after one specified key press. Classify the selected key from the pre-press queue, then determine the rearrangement separately.

## Possible Strategies
Use records from the same instance, key, and case. Prefer records with the same inspected-color positions. Compare records with different positions to distinguish a fixed-slot operation from one that follows a card of the inspected color. If plausible rules produce different orders for the current layout, report the uncertainty rather than presenting one as confirmed.

## Retrieved Lessons
The Q01 records support the following patterns. All positions refer to the queue before the press. A move preserves the relative order of the other five cards; a swap leaves all other positions unchanged.

- **K1 (red):** BOTH_LEFT swaps the reds for all three left-half pairs. BOTH_RIGHT moves slot 4 to the back for pairs (4,5) and (4,6); moving the earlier red also fits those records and would differ at untested pair (5,6). SPLIT moves the right-half red to the front in the recorded layouts.
- **K2 (blue):** BOTH_LEFT moves the later blue to the back. Records H15 and H18 show this for pair (1,2); other records show it for pair (2,3), ruling out a fixed source slot. Pair (1,3) is untested. BOTH_RIGHT moves slot 4 to the front for pairs (4,5) and (4,6); moving the earlier blue also fits and would differ at untested pair (5,6). SPLIT swaps the blues in all recorded layouts; pair (1,4) is untested.
- **K3 (green):** BOTH_LEFT moves slot 1 to the back for pairs (1,2) and (1,3); moving the earlier green also fits and would differ at untested pair (2,3). BOTH_RIGHT swaps the greens for all three right-half pairs. SPLIT moves the right-half green to the back when it starts at slot 4 or 5. The same rule predicts no change at slot 6, which is untested.

## Execution Checklist
1. Read the instance ID, selected key, inspection-color map, and six card IDs in order. Find both cards of the selected color: BOTH_LEFT means both are in slots 1–3, BOTH_RIGHT means both are in slots 4–6, and SPLIT means one is in each half.
2. Match the key, case, and inspected-color positions to the evidence. Apply the supported rearrangement to the full IDs, not just their colors.
3. Verify that each original ID appears exactly once and that unaffected cards stayed fixed for a swap or kept their relative order for a move. Give the resulting front-to-back order, with a caveat only if uncertainty affects the prediction.

For the recorded input pattern B76 B63 R16 R25 G36 G31 with K2 selected, blue occupies slots 1 and 2. The matching BOTH_LEFT evidence moves B63 from slot 2 to the back. The predicted order is **B76 R16 R25 G36 G31 B63**.

## Cautions
Do not transfer rules across instances, keys, or cases. Card digits identify cards but do not determine behavior; a color-only match can hide an incorrect order. Reclassify from the new queue before any subsequent transition. A no-op still costs a press, and a one-submission prediction does not provide a trial for testing a guess.

Current observations and environment feedback always override this skill.