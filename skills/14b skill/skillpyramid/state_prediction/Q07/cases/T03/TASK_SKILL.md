# Q07 K2-SPLIT Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 when the inspected color (R) is in a SPLIT position case (one card in positions 1-3, one in 4-6) for Instance Q07.

## Possible Strategies
1. Identify the two red cards in the current queue
2. Confirm they are in SPLIT positions (1-3 and 4-6)
3. Apply the K2-SPLIT rearrangement rule from validated trajectories
4. Construct the new queue using the permutation order from the rule

## Retrieved Lessons
- From `q07-rearrangement-pattern`: The general framework for key-branch conditional logic requires identifying inspection color, determining position branch, and applying key-specific rules.
- From `state-prediction-q07-h02`: The K2-SPLIT rule uses permutation [5,1,2,3,4,6] (original[5], original[1], original[2], original[3], original[4], original[6]).
- From `state-prediction-q07-h19`: Position case validation confirms SPLIT when cards are in different halves.

## Execution Checklist
1. Locate both red cards in current queue: R88 (pos 1) and R12 (pos 5)
2. Verify SPLIT case: R88 in positions 1-3, R12 in positions 4-6
3. Apply K2-SPLIT rule: Use permutation [5,1,2,3,4,6]
   - New position 1: original 5 (R12)
   - New position 2: original 1 (R88)
   - New position 3: original 2 (B15)
   - New position 4: original 3 (G93)
   - New position 5: original 4 (B23)
   - New position 6: original 6 (G8)
4. Construct next_state: [R12, R88, B15, G93, B23, G8]

## Cautions
- This rule applies only to K2 with SPLIT R cards in Instance Q07
- Assumes rule consistency across states as observed in trajectory H02
- No data for K2-BOTH_LEFT or K2-BOTH_RIGHT cases in this context

Current observations and environment feedback always override this skill.