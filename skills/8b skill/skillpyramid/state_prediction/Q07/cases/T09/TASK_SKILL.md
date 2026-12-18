# Predict K3 BOTH_LEFT Queue Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when the target color (Green) cards are both in the left half (positions 1–3).

## Possible Strategies
1. Confirm the current positions of the two Green cards.
2. Apply the specific rule for K3's BOTH_LEFT case.
3. Generate the new queue state based on the rearrangement.

## Retrieved Lessons
- **state-prediction-q07-h12**: For K3's BOTH_LEFT case, move the Green cards to positions 2 and 5.
- **state-prediction-q07-h06**: Green cards in split cases are swapped between halves, but this applies to split cases, not BOTH_LEFT.
- **card-halves-rearrangement**: Only applicable to split cases, not BOTH_LEFT.

## Execution Checklist
1. **Identify Green Cards**: Current queue has G30 (pos1) and G5 (pos3).
2. **Apply K3 BOTH_LEFT Rule**: Move G30 to position 2 and G5 to position 5.
3. **Generate New Queue**:
   - Position 1: R31 (original pos2)
   - Position 2: G30 (original pos1)
   - Position 3: B44 (original pos4)
   - Position 4: B64 (original pos5)
   - Position 5: G5 (original pos3)
   - Position 6: R59 (original pos6)

## Cautions
- Assumes the rule from state-prediction-q07-h12 is valid for BOTH_LEFT cases.
- No action is taken if the rule is not explicitly defined for BOTH_LEFT.
- The queue must maintain six distinct cards in order.