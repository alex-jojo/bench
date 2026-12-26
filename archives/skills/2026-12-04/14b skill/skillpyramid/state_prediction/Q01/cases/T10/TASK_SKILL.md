# Color-Key Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue configuration after pressing a key (K1, K2, K3) based on the color-specific position case (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the target color's cards.

## Possible Strategies
Apply key-specific rearrangement rules based on the spatial configuration of the inspected color's cards. For K2 (Blue) with BOTH_RIGHT case, move the first blue card in the right half to the front position.

## Retrieved Lessons
- **color-based-card-rearrangement**: Provides abstract pattern for color-specific spatial transformations
- **state-prediction-q01-h17**: Confirms that when K2 is pressed and both blue cards are in the right half (positions 4-6), the first blue card in the right half moves to the front position
- **state-prediction-q01-h02**: Validates that K2 with BOTH_RIGHT case moves the first blue card in the right half to front

## Execution Checklist
1. Identify the target color for K2 (Blue)
2. Locate both blue cards in the queue: B93 (position 5) and B91 (position 6)
3. Confirm position case is BOTH_RIGHT (both in positions 4-6)
4. Apply K2 rule for BOTH_RIGHT: Move the first blue card in the right half (position 5: B93) to front position (position 1)
5. Update queue: [B93, R67, G63, G90, R46, B91]

## Cautions
- Assumes deterministic transformations as observed in Q01 trajectories
- Only applies to the specific BOTH_RIGHT case for K2 (Blue)
- Does not account for unobserved configurations or alternative rules

Current observations and environment feedback always override this skill.