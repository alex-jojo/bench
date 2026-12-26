# Key-Branch Queue Transformation for K2-SPLIT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when the inspected color R cards are in a SPLIT configuration (one in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify the two R cards in the current queue.
2. Confirm they are in SPLIT configuration (positions 1-3 and 4-6).
3. Apply the K2-SPLIT rearrangement rule: move the left R to position 6 and the right R to position 4.
4. Reconstruct the queue with these changes, preserving other card positions.

## Retrieved Lessons
- From `state-prediction-q08-h20`: When K2 is pressed with R cards in SPLIT (positions 2 and 5), the left R moves to position 6 and the right R moves to position 4.
- From `key-branch-rearrangement-framework-for-queue-transformation`: The same key-branch combination (K2-SPLIT) always applies the same deterministic rule.

## Execution Checklist
1. **Identify R cards**: Locate both R cards in the current queue (G5, R62, G85, R65, B31, B93).
   - R cards are at positions 2 (R62) and 4 (R65).
2. **Verify SPLIT configuration**: Confirm one R is in positions 1-3 (R62 at position 2) and one in 4-6 (R65 at position 4).
3. **Apply K2-SPLIT rule**:
   - Move R62 (position 2) to position 6.
   - Move R65 (position 4) to position 4 (no change, but other cards shift to fill gaps).
   - The new queue becomes: [G5, G85, B31, R65, B93, R62].

## Cautions
- This rule is specific to the observed instance Q08 and may not generalize to other instances.
- If the R cards are not in SPLIT configuration, this rule does not apply.
- The rule assumes no additional hidden constraints not mentioned in the retrieved skills.

Current observations and environment feedback always override this skill.