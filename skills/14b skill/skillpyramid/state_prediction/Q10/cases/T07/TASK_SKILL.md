# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the inspected color's spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the inspection color based on the key (K1: G, K2: B, K3: R).
2. Locate both cards of the inspection color in the current queue.
3. Determine their spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT).
4. Apply the key-specific rearrangement rule for that configuration.
5. Compute the resulting queue configuration based on observed patterns.

## Retrieved Lessons
- **key-color-configuration-rearrangement**: General pattern where key presses trigger configuration-dependent rearrangements.
- **state-prediction-q10-h05**: For K1 (G) with BOTH_LEFT, both G cards shift left by one position, and the card at position 1 moves to the end.
- **state-prediction-q10-h04**: For K1 (G) with BOTH_RIGHT, the leftmost G moves to the front, and the card at position 4 moves to the end.
- **state-prediction-q10-h08**: For K1 (G) with BOTH_LEFT, both G cards shift left, with the first card moving to the end.

## Execution Checklist
1. **Identify inspection color**: K1 → G, K2 → B, K3 → R.
2. **Locate both cards of the inspection color**:
   - Current queue: G40, R24, G43, R19, B17, B70.
   - G cards are at positions 1 (G40) and 3 (G43).
3. **Determine position case**: Both G cards are in positions 1-3 → BOTH_LEFT.
4. **Apply K1 (G) rearrangement rule for BOTH_LEFT**:
   - Shift both G cards left by one position (G43 moves to position 1, G40 moves to position 2).
   - Move the card that was at position 1 (G40) to the end of the queue.
5. **Compute new queue**:
   - Original queue: [G40, R24, G43, R19, B17, B70]
   - After rearrangement: [G43, R24, R19, B17, B70, G40]

## Cautions
- Rules may vary between trajectories; always verify against observed patterns.
- This rule applies only to BOTH_LEFT and BOTH_RIGHT cases; SPLIT cases are untested for K1 in this instance.
- Ensure the same key and configuration consistently use the same rule within a trajectory.

Current observations and environment feedback always override this skill.