# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) when both B cards are in the right half (positions 4-6).

## Possible Strategies
1. Confirm K3 inspects color B.
2. Verify both B cards are in positions 4-6.
3. Apply BOTH_RIGHT rearrangement rule for K3.
4. Move the right B card to the left half using the shared split-case delegation rule.

## Retrieved Lessons
- **move-right-card-to-left-half-in-split-cases**: Relocates the right card of the target color to the left half during split cases.
- **state-prediction-q04-h04**: For K3 in split cases, move the right B card to position 4 (left half).
- **state-prediction-q04-h20**: For K3 in BOTH_RIGHT, shift both B cards left by one position.

## Execution Checklist
1. **Identify Key and Color**: K3 inspects color B.
2. **Verify Position Case**: Both B cards are in positions 4-6 (B80 at 4, B31 at 5).
3. **Apply BOTH_RIGHT Rule**: 
   - Move the right B card (B31 at position 5) to the left half.
   - The card previously at position 3 (G21) shifts right to position 5.
4. **Generate Next State**: 
   - New queue: [R17, G84, B31, B80, G21, R93].

## Cautions
- Assumes correct rule application for BOTH_RIGHT cases.
- Depends on accurate position case identification.
- The exact movement logic is inferred from split-case delegation rules.