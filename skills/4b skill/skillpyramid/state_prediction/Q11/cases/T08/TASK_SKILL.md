# Key-Driven Queue Rearrangement for SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with a SPLIT case, focusing on rearranging Red (R) cards when they are split between the left and right halves.

## Possible Strategies
1. Identify the two Red cards in the current queue.
2. Determine if they are split (one in left half, one in right half).
3. Apply the SPLIT rule for K1 (Red): 
   - Left Red card moves to the left half (position 3).
   - Right Red card remains in the right half (position 6).
4. Generate the next state based on the rule.

## Retrieved Lessons
- **K1 (Red) SPLIT Rule**: When Red cards are split, the left card stays in the left half, and the right card stays in the right half (no swap). This is supported by trajectory H20, where pressing K1 on split R cards (positions 3 and 6) leaves the queue unchanged.
- **Consistency Check**: Rules must align with observed patterns (e.g., no change in split cases for K1).

## Execution Checklist
1. **Identify Red cards**: Locate both R cards in the current queue.
   - Current queue: R15 (position 3), R29 (position 6).
2. **Determine case**: Check if cards are split (one in left half, one in right).
   - Yes: R15 (position 3) in left, R29 (position 6) in right.
3. **Apply SPLIT rule for K1**:
   - Left R (position 3) remains in left half.
   - Right R (position 6) remains in right half.
   - No swap occurs; queue remains unchanged.
4. **Generate next state**: Output the same queue as the initial state.

## Cautions
- **No Change Rule**: If Red cards are split, pressing K1 does nothing. This is confirmed by trajectory H20.
- **Budget Constraint**: Pressing K1 costs one action even if the queue remains unchanged.
- **Unresolved Cases**: Rules for BOTH_LEFT/BOTH_RIGHT for K1 are untested and require further evidence.

Current observations and environment feedback always override this skill.