# Key-Color Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with inspected color G in BOTH_LEFT case.

## Possible Strategies
1. Identify inspected color (G) and case (BOTH_LEFT) from task parameters.
2. Locate both G cards in the current queue: G35 (position 2) and G19 (position 3).
3. Apply K3's rule for BOTH_LEFT: swap the two green cards.
4. Execute the swap operation on the queue.

## Retrieved Lessons
- For K3 (Green) with BOTH_LEFT case: swap the two green cards.
- The same key and case always use the same rule (swap in this case).
- Actions that leave the queue unchanged still count as one action.

## Execution Checklist
- Confirm inspected color is G and case is BOTH_LEFT.
- Identify both G cards in positions 1–3.
- Swap the two green cards in the queue.
- Validate the resulting queue reflects the swap.

## Cautions
- Ensure the rule table for K3 and BOTH_LEFT is applied consistently.
- The same key and case always use the same rule (swap here).
- Current observations and environment feedback always override this skill.