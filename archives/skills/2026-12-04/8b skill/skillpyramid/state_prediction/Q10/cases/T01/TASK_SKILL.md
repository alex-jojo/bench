# Predict K2 Rearrangement with BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color B) with the BOTH_LEFT position case, applying position-based card rearrangement rules.

## Possible Strategies
1. Verify both B cards are in positions 1-3 (left half)
2. Execute K2 press with BOTH_LEFT case
3. Apply the rule: move both B cards to the right half (positions 4-6)

## Retrieved Lessons
- **position-based-card-rearrangement**: Move both cards to the right half for BOTH_LEFT case
- **state-prediction-q10-h20**: K2 (B) in BOTH_LEFT requires moving both cards to the right half
- **state-prediction-q10-h08**: Delegates to atomic rule for consistent behavior

## Execution Checklist
1. **Verify Position Case**: Confirm both B cards are in positions 1-3
   - Current queue: [B44, B12, R43, G18, G34, R94]
   - B cards are at positions 1 and 2 → BOTH_LEFT

2. **Apply Rearrangement Rule**: Move both B cards to the right half
   - Original positions: 1 (B44), 2 (B12)
   - New positions: 4 (B44), 5 (B12)

3. **Update Queue State**:
   - Move B44 from position 1 to 4
   - Move B12 from position 2 to 5
   - Resulting queue: [R43, G18, R94, B44, B12, G34]

## Cautions
- Ensure position case verification precedes action
- Validate color-key mapping consistency (K2→B)
- The same key-case pair follows the same rearrangement logic
- No card swaps beyond defined cases
- Current observations and environment feedback always override this skill