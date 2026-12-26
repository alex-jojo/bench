# Predict Board State for P10 g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a g2 glyph (button G at row 3, column 1) with known pre-click values.

## Possible Strategies
1. Toggle the clicked cell's value (0 ↔ 1) using the base toggle operation
2. Apply glyph-specific neighbor updates based on original value (0 in this case)
3. Clip changes at board boundaries and apply updates simultaneously

## Retrieved Lessons
- **toggle-clicked-cell-value**: Provides base operation to flip clicked cell value without affecting neighbors
- **state-prediction-p10-h12**: Demonstrates glyph-specific state transitions where g2 flips left neighbor when original value is 0

## Execution Checklist
1. Confirm clicked cell (G) has value 0 from pre-click state "010011011"
2. Toggle G's value from 0 → 1 using atomic toggle operation
3. Apply g2 rule: when original value is 0, flip left neighbor
   - G is at column 1 (leftmost), so no left neighbor exists
   - Boundary clipping prevents out-of-bounds changes
4. Maintain all other cells unchanged
5. Apply updates simultaneously using original board state

## Cautions
- Neighbor rules depend on unstated rule tables; rely on retrieved skill patterns
- Boundary clipping must be strictly enforced (no left neighbor for column 1)
- No chained clicks allowed - only apply updates from original state

Current observations and environment feedback always override this skill.