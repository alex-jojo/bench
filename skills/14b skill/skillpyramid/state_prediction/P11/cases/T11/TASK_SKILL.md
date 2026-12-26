# Predict Board State for Instance P11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a specific cell with known glyph and value, applying glyph-specific transition rules with simultaneous updates.

## Possible Strategies
1. Identify the clicked cell's glyph and original value
2. Apply glyph-specific rules for toggling self and neighbors
3. Use original board state for simultaneous updates
4. Clip changes at board boundaries

## Retrieved Lessons
- **cell-toggle-self**: Core mechanism to flip clicked cell's value (0↔1)
- **state-prediction-p11-h04**: Glyph-specific rules for g1/g2/g3 with shared toggle operations
- **state-prediction-p11-h17**: Instance-specific toggle reuse patterns with neighbor interactions

## Execution Checklist
1. Confirm clicked cell is H (position 8) with value 0
2. Apply g3 rule for value 0: 
   - Toggle self (H) using cell-toggle-self
   - Flip right neighbor (I) if within bounds
3. Use original board state "011111001" for calculations
4. Update H (0→1) and I (1→0)
5. Leave all other cells unchanged
6. Combine results into new board state string

## Cautions
- Must use original values for all calculations
- Neighbor effects depend on both clicked and neighbor values
- Updates must be applied simultaneously, not sequentially
- Boundary checks required for neighbor interactions

Current observations and environment feedback always override this skill.