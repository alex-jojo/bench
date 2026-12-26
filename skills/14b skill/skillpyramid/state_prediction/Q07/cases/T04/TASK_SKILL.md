# Q07 K2-SPLIT Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 when the inspected color (R) is in a SPLIT position (one card in positions 1-3, one in 4-6) for Instance Q07.

## Possible Strategies
1. Identify the two red cards in the current queue (R83 at position 3, R15 at position 5)
2. Confirm SPLIT position case (positions 3 and 5 span both halves)
3. Apply the K2-SPLIT permutation rule: [5,1,2,3,4,6]
4. Construct the new queue by copying cards from original positions in this order

## Retrieved Lessons
- From `state-prediction-q07-h02`: K2-SPLIT uses permutation [5,1,2,3,4,6] (rotates first five positions left by one)
- From `state-prediction-q07-h07`: Confirmed this permutation matches K2-SPLIT behavior (rotating first five positions)
- From `q07-rearrangement-pattern`: Validated that key-branch logic requires applying specific permutation rules for each key/branch combination

## Execution Checklist
1. Verify current queue: [B90, B77, R83, G36, R15, G38]
2. Locate red cards (positions 3 and 5)
3. Confirm SPLIT case (one in left half, one in right half)
4. Apply K2-SPLIT permutation [5,1,2,3,4,6]:
   - New position 1: original position 5 (R15)
   - New position 2: original position 1 (B90)
   - New position 3: original position 2 (B77)
   - New position 4: original position 3 (R83)
   - New position 5: original position 4 (G36)
   - New position 6: original position 6 (G38)
5. Construct final queue: [R15, B90, B77, R83, G36, G38]

## Cautions
- This rule applies only to K2 with SPLIT position case for red cards
- No evidence for K2-BOTH_LEFT or K2-BOTH_RIGHT in this context
- Always verify branch classification before applying rules
- If permutation rules change between trajectories, this skill may need revalidation

Current observations and environment feedback always override this skill.