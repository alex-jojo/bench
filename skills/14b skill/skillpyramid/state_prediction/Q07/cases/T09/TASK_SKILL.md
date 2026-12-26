# Q07 K3 BOTH_LEFT Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 in Instance Q07 when both inspected color G cards are in positions 1-3 (BOTH_LEFT case).

## Possible Strategies
1. Identify both G cards in the current queue
2. Validate they occupy positions 1-3 (BOTH_LEFT case)
3. Apply the K3-specific rearrangement rule for BOTH_LEFT
4. Generate the new queue state by moving the first G to position 6 and the second G to position 1 while keeping other positions unchanged

## Retrieved Lessons
- From **q07-rearrangement-pattern**: Key-specific permutation rules depend on the branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) and require accurate branch determination
- From **state-prediction-q07-h03**: When K3 is pressed and both G cards are in positions 1-3, the first G (earlier position) moves to position 6 and the second G (later position in the left half) moves to position 1
- From **state-prediction-q07-h19**: Confirmed that K3-BOTH_LEFT involves swapping G cards and moving the second G to position 6

## Execution Checklist
1. Confirm inspection color for K3 is G
2. Locate both G cards in the current queue: [G30, R31, G5, B44, B64, R59]
   - G30 at position 1
   - G5 at position 3
3. Validate BOTH_LEFT case (both G cards in positions 1-3)
4. Apply K3-BOTH_LEFT rule:
   - Move G30 (position 1) to position 6
   - Move G5 (position 3) to position 1
   - Keep other cards (positions 2, 4, 5) unchanged
5. Construct new queue: [G5, R31, B44, B64, R59, G30]

## Cautions
- This rule applies only to K3-BOTH_LEFT configuration
- Assumes the same permutation pattern as validated in trajectories H03 and H19
- If G cards are not in positions 1-3, this rule does not apply
- No evidence for K3-BOTH_RIGHT or other key-branch combinations

Current observations and environment feedback always override this skill.