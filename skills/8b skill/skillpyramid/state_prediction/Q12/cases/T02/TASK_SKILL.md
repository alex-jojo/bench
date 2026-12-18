# Predict K1 Rearrangement (Split Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply K1's rearrangement rule for SPLIT cases to predict the queue state after pressing the key.

## Possible Strategies
1. Confirm the SPLIT case for color B by checking card positions.
2. Apply K1's predefined rule for SPLIT cases: move the left blue card to position 3.
3. Generate the next_state by reordering the queue according to the rule.

## Retrieved Lessons
- **rearrangement-rules-keys-k1-k2-k3**: K1 (Blue) in SPLIT case requires moving the left blue card to position 3. Example: B at positions 1 and 4 → move left B to position 3.

## Execution Checklist
- **State Check**: Verify the current queue is `[G26, B71, G9, R28, R25, B50]`.
- **Action**: Press K1 (Blue) with SPLIT case (B71 at position 2, B50 at position 6).
- **Transformation**: Move left blue card (B71 at position 2) to position 3. Resulting queue: `[G26, G9, B71, R28, R25, B50]`.

## Cautions
- Assumes consistent rule application for K1-SPLIT cases.
- Actions that leave the queue unchanged still cost one action.
Current observations and environment feedback always override this skill.