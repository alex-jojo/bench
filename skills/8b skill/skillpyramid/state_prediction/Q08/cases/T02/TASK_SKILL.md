# Predict K1 Rearrangement for BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color G) with a BOTH_RIGHT position case, applying key-specific rearrangement rules.

## Possible Strategies
1. Identify G card positions in the current queue.
2. Verify the position case is BOTH_RIGHT (positions 4-6).
3. Apply K1's rearrangement rule for BOTH_RIGHT: move the left G card to position 1.
4. Generate the next_state by reordering cards according to the rule.

## Retrieved Lessons
- **card-position-based-rearrangement**: Use position-specific transformations for BOTH_LEFT/BOTH_RIGHT/SPLIT cases.
- **state-prediction-q08-h18**: For K1 (G) in BOTH_RIGHT, move the left G card to position 1.
- **state-prediction-q08-h01**: Apply key-specific rules overriding shared logic for K1 in BOTH_RIGHT.

## Execution Checklist
1. **Identify G Cards**: Current queue has G87 (position 4) and G32 (position 5).
2. **Verify Case**: Both G cards are in positions 4-6 → BOTH_RIGHT.
3. **Apply Rule**: Move left G (position 4) to position 1. The card at position 1 (B87) shifts to position 4.
4. **Generate next_state**: 
   - Position 1: G87 (from position 4)
   - Position 4: B87 (original position 1)
   - Other cards remain unchanged: B3 (2), R21 (3), G32 (5), R58 (6).

## Cautions
- Ensure correct identification of card positions.
- Verify the case validity before applying rules.
- The movement of non-G cards is implied by the position shift of G cards.
- This assumes the rule for K1 in BOTH_RIGHT is to move the left G to position 1, overriding shared logic.

Current observations and environment feedback always override this skill.