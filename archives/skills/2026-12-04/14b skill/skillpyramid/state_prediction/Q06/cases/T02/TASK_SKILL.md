# Color-Key Rearrangement Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) based on the color distribution (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color and key-specific transformation rules.

## Possible Strategies
1. Identify the inspected color based on the pressed key (K1 → G, K2 → B, K3 → R)
2. Determine the distribution of the two inspected-color cards:
   - BOTH_LEFT: Both cards in positions 1–3
   - SPLIT: One card in positions 1–3, the other in positions 4–6
   - BOTH_RIGHT: Both cards in positions 4–6
3. Apply the key-specific, distribution-dependent transformation rule:
   - For K3/BOTH_LEFT: Swap positions 1 and 5 (based on observed patterns in state-prediction-q06-h04 and state-prediction-q06-h15)

## Retrieved Lessons
- **color-distribution-based-rearrangement**: Provides foundation for color-based transformation logic, emphasizing position-specific rules for each key.
- **state-prediction-q06-h15**: Confirmed that K3/BOTH_LEFT swaps positions 1 and 5 (e.g., R85 moved from position 1 to 5, B45 moved from 5 to 1).
- **state-prediction-q06-h04**: Confirmed K3/BOTH_LEFT swaps positions 1 and 5 (e.g., R34 moved from position 1 to 5, B62 moved from 5 to 1).

## Execution Checklist
1. **Identify target color**: For K3, the inspected color is R (red).
2. **Locate red cards**: In the current queue `[R15, R39, B78, G99, B25, G55]`, red cards are at positions 1 (R15) and 2 (R39).
3. **Determine position case**: Both red cards are in positions 1–3 → BOTH_LEFT.
4. **Apply K3/BOTH_LEFT transformation**:
   - Swap position 1 with position 5.
   - Position 1 (R15) ↔ Position 5 (B25).
5. **Compute resulting queue**:
   - New position 1: B25
   - New position 5: R15
   - Remaining cards unchanged: `[B25, R39, B78, G99, R15, G55]`

## Cautions
- This rule applies only to K3/BOTH_LEFT cases observed in state-prediction-q06-h04 and state-prediction-q06-h15. Unobserved cases (e.g., K3/SPLIT, K3/BOTH_RIGHT) require further evidence.
- Avoid assuming universal rules across all trajectories; rely on observed patterns.
- Ensure the queue contains exactly two cards of the inspected color (R) for this rule to apply.

Current observations and environment feedback always override this skill.