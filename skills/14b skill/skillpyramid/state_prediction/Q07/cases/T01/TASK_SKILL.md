# Queue State Prediction for K1 Press (B Split Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (B inspection) when the blue cards are in a SPLIT configuration (one in positions 1–3, one in 4–6).

## Possible Strategies
1. Identify the two blue cards in the current queue
2. Confirm their positions fall into the SPLIT case (one in left half, one in right half)
3. Apply the K1-specific transformation for SPLIT case: move the right-half blue card to the left half (specifically to position 3)
4. Verify the resulting queue state matches the transformation rule

## Retrieved Lessons
- From "color-positional-rearrangement": The SPLIT case requires identifying cards in opposite halves and applying case-specific rules
- From "state-prediction-q07-h06": K1 in SPLIT case moves the right-half blue card to the left half (e.g., position 4 → 3)
- From "state-prediction-q07-h03": K1 in SPLIT case requires swapping blue cards and altering adjacent positions

## Execution Checklist
1. Confirm current queue: [R86, B86, G51, R69, B6, G1]
2. Identify blue cards: B86 (position 2), B6 (position 5)
3. Validate SPLIT case: One blue in left half (position 2), one in right half (position 5)
4. Apply transformation: Move B6 (position 5) to position 3, swapping with G51
5. Resulting queue: [R86, B86, B6, R69, G51, G1]

## Cautions
- This rule applies only to the SPLIT case for K1 (B inspection)
- No transformation occurs if blue cards are in BOTH_LEFT or BOTH_RIGHT configurations
- The specific position adjustment (moving to position 3) is instance-specific and may vary

Current observations and environment feedback always override this skill.