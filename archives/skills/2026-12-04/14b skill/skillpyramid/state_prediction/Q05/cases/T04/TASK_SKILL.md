# Color-Based Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-rearrangement prediction for tasks involving deterministic key presses (K1, K2, K3) that trigger color-specific rearrangements based on the spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT) of inspected colors.

## Possible Strategies
1. Identify the inspected color based on the key pressed (K1 → B, K2 → R, K3 → G).
2. Locate both cards of the inspected color in the queue.
3. Determine the spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT) of these cards.
4. Apply the key-specific rearrangement rule for the identified distribution (from tested cases in Q05).
5. Compute the new queue configuration by applying the rule.

## Retrieved Lessons
- **color-based-conditional-card-rearrangement**: Framework for handling spatial distribution and key-specific rules.
- **state-prediction-q05-h06**: Observed that K3 (G) - SPLIT case moves the left G to position 4 and the right G to position 6.
- **state-prediction-q05-h05**: Confirmed that in SPLIT cases, the left G moves to position 4, and the right G moves to position 6.
- **state-prediction-q05-h10**: Indicates that K3 (G) - SPLIT may involve swapping positions of the two G cards across the queue.

## Execution Checklist
1. **Identify inspected color**: K3 → G.
2. **Locate G cards**: In the current queue [R46, G54, R95, B14, B30, G1], G cards are at positions 2 (G54) and 6 (G1).
3. **Determine position case**: SPLIT (G cards in positions 2 and 6).
4. **Apply K3 (G) - SPLIT rule**: From state-prediction-q05-h05 and h06, the left G (position 2) moves to position 4, and the right G (position 6) moves to position 6 (no change). The card displaced by the left G (B14 at position 4) moves to position 2.
5. **Compute new queue**:
   - Original: [R46, G54, R95, B14, B30, G1]
   - After: [R46, B14, R95, G54, B30, G1]

## Cautions
- Assumes deterministic rules for (K3, SPLIT) as observed in Q05 trajectories.
- Does not account for untested cases (e.g., K3 (G) - BOTH_LEFT or BOTH_RIGHT).
- If the environment's rules differ from observed Q05 patterns, the prediction may be incorrect.

Current observations and environment feedback always override this skill.