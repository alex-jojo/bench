# Queue Rearrangement for K3-SPLIT (R Color)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when the inspected color (R) is in a SPLIT configuration (one R in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify the two R cards in the current queue.
2. Confirm they are in a SPLIT configuration (one in left half, one in right half).
3. Apply the K3-SPLIT rearrangement rule: 
   - Take positions 1-3, then positions 5-6, then position 4 from the original queue.
   - This shifts the right-half R to position 6 and moves the fourth position card to the end.

## Retrieved Lessons
- From **state-prediction-q02-h09**: When K3 is pressed with R cards in SPLIT configuration (e.g., positions 2 and 4), the queue rearranges by taking positions 1-3, then 5-6, then position 4 (source order [1,2,3,5,6,4]).
- From **state-prediction-q02-h06**: K3-SPLIT behavior involves moving the R card from the right half to position 6 while shifting the fourth position card to the end.

## Execution Checklist
1. **Identify R Cards**: Locate both R cards in the current queue. In the given case, they are at positions 2 (R34) and 6 (R23).
2. **Verify SPLIT Configuration**: Confirm one R is in positions 1-3 (R34 at position 2) and the other in 4-6 (R23 at position 6).
3. **Apply Rearrangement Rule**: 
   - New queue order = [1, 2, 3, 5, 6, 4] from original positions.
   - Original positions: [G32, R34, G16, B69, B46, R23].
   - New queue: [G32, R34, G16, B46, R23, B69].

## Cautions
- This rule assumes consistency with the observed behavior in H09 and H06. If unobserved cases arise (e.g., different R positions), further testing is required.
- Always verify the initial positions of the inspected color before applying any rule.
- The rule applies only to K3 and SPLIT configuration for R; other keys/branches require separate rules.

Current observations and environment feedback always override this skill.