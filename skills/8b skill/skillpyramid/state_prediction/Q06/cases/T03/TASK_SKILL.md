# Predict K2 Split Color Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when the blue cards are in a SPLIT position case (one in the left half, one in the right half).

## Possible Strategies
1. Identify the positions of both blue cards in the current queue.
2. Confirm the SPLIT case (one blue card in positions 1-3, one in positions 4-6).
3. Apply the specific K2 SPLIT rearrangement rule derived from observed patterns.
4. Generate the new queue state based on the rule.

## Retrieved Lessons
- **K2 SPLIT Rule**: From state-prediction-q06-h15 and state-prediction-q06-h06, the consistent rule is that pressing K2 swaps the left blue card (in the left half) with the first position of the right half (position 4), and the right blue card (in the right half) with the last position of the left half (position 3). This results in a direct swap between positions 2 and 4.

## Execution Checklist
- **Identify Blue Cards**: Confirm blue cards are at positions 2 (B1) and 4 (B63).
- **Apply Swap**: Swap cards at positions 2 and 4.
- **Generate Next State**: 
  - Position 1: G92
  - Position 2: B63
  - Position 3: G76
  - Position 4: B1
  - Position 5: R89
  - Position 6: R45

## Cautions
- Assumes the rule applies consistently as observed in state-prediction-q06-h15.
- Requires accurate initial position detection to avoid errors.
- No generalization to other cases (BOTH_LEFT/BOTH_RIGHT) due to limited data.