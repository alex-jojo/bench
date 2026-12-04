# State Prediction for Instance P10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (E) with a known value (1) and glyph (g2) using glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules for g2, using the original board state to compute simultaneous cell updates. Toggle the clicked cell and its right neighbor if in bounds.

## Retrieved Lessons
- **toggle-cell-value**: Provides base mechanism for cell value inversion (0 ↔ 1)
- **state-prediction-p10-h14**: Demonstrates integration of toggle operations with glyph-specific rules for g2
- **state-prediction-p10-h13**: Confirms that g2 toggles itself and right neighbor when value is 1

## Execution Checklist
1. **Verify initial state**: Confirm board state is "111110100" (A-I: 1,1,1,1,1,0,1,0,0)
2. **Identify clicked cell**: E (position 5 in state_order) with value 1
3. **Apply g2 rule for value 1**: 
   - Toggle E (position 5) from 1 → 0
   - Toggle F (position 6, right neighbor) from 0 → 1
4. **Clip at boundaries**: No out-of-bounds cells to affect
5. **Apply changes simultaneously**: Use original board state as reference
6. **Compute final state**: 111101100 (A-I: 1,1,1,1,0,1,1,0,0)

## Cautions
- Only the clicked cell (E) and its right neighbor (F) are modified
- Changes are applied simultaneously using the original board state
- No chained clicks or additional operations are triggered
- Rules apply independently of remaining clicks or goals

Current observations and environment feedback always override this skill.