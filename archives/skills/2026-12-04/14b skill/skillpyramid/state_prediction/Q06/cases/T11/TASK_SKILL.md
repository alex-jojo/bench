# Color-Key Rearrangement Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) based on the color distribution of the inspected color and the position case (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
Apply key-specific, distribution-dependent transformation rules derived from observed patterns in provisional skills. For K2 (inspects blue) in the BOTH_LEFT case, move blue cards to the right by one position, displacing the card in the target position.

## Retrieved Lessons
- **color-distribution-based-rearrangement**: Color-specific transformation patterns for key presses.
- **hierarchical-card-rearrangement-framework**: Key-specific rule application hierarchy based on distribution.
- **state-prediction-q06-h15**: Observed that K2 in BOTH_LEFT case moves blue cards to positions 3 and 4, displacing the card in position 4 to position 2.

## Execution Checklist
1. **Identify inspected color**: K2 → Blue (B).
2. **Locate blue cards**: Current queue: R18 (1), B32 (2), B79 (3), R79 (4), G62 (5), G11 (6). Both blue cards are in positions 2 and 3 (BOTH_LEFT).
3. **Apply K2 rule for BOTH_LEFT**: Move blue cards to positions 3 and 4, displacing the card in position 4 (R79) to position 2.
4. **Validate resulting state**: 
   - New queue: R18 (1), R79 (2), B32 (3), B79 (4), G62 (5), G11 (6).
   - Ensure no duplicate cards and all six distinct cards remain.

## Cautions
- Assumes K2's BOTH_LEFT rule is consistent with observed patterns (e.g., h15's movement of blue cards to positions 3 and 4).
- Avoid applying rules for untested cases (e.g., K2 in SPLIT or BOTH_RIGHT).
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.