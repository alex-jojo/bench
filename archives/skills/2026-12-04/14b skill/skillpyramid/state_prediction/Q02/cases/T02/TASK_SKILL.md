# Card Rearrangement Prediction for Q02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (which inspects blue cards) when the blue cards are in a SPLIT configuration (one in left half, one in right half).

## Possible Strategies
1. Identify the two blue cards (B35 and B95) in the current queue.
2. Confirm they are in SPLIT configuration (B35 in position 2, B95 in position 6).
3. Apply the K1-SPLIT rule: Swap the first card in the left half (position 1) with the first card in the right half (position 4).

## Retrieved Lessons
- From state-prediction-q02-h10: When K1 is pressed with B cards split (positions 3 and 4), the first card in left half (position 1) swaps with first card in right half (position 4).
- From state-prediction-q02-h06: K1-SPLIT swaps left-half position 1 with right-half position 4.

## Execution Checklist
1. Verify blue cards are in SPLIT configuration (B35 at position 2, B95 at position 6).
2. Swap queue[0] (G42) with queue[3] (R7).
3. Resulting queue: [R7, B35, R71, G42, G2, B95].

## Cautions
- This rule applies specifically to K1 with SPLIT blue cards. Other keys/configurations require different rules.
- If the blue cards were in BOTH_LEFT or BOTH_RIGHT, different rules would apply (not tested here).
- The exact rule was inferred from limited observations and may require validation.

Current observations and environment feedback always override this skill.