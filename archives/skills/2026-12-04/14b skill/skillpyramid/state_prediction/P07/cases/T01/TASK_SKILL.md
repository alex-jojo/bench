# Predict Board State for Instance P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (button H, glyph g2) with a known initial value (0) using glyph-specific rules.

## Possible Strategies
Use the `cell-self-toggle` pattern for the clicked cell and apply glyph-specific neighbor rules. For g2 with value 0, toggle the clicked cell and its right neighbor.

## Retrieved Lessons
- **cell-self-toggle**: Toggle the clicked cell's value without affecting neighbors (used when the rule specifies self-only toggling).
- **state-prediction-p07-h16**: For g2 with value 0, toggle the clicked cell and its right neighbor (if exists).

## Execution Checklist
1. **Identify the clicked cell** (button H, column 2, row 3).
2. **Check the clicked cell's value** (given as 0).
3. **Apply glyph-specific rule for g2 with value 0**: Toggle the clicked cell (H) and its right neighbor (I).
4. **Clip changes at board boundaries**: I is the rightmost cell (column 3), so no further neighbors.
5. **Use original board state** for simultaneous updates:
   - Original board: `000011101` (A-I: 0 0 0 0 1 1 1 0 1)
   - Toggle H (0→1) and I (1→0).
6. **Final board state**: `000011110` (A-I: 0 0 0 0 1 1 1 1 0)

## Cautions
- Assumes no additional effects beyond toggling the clicked cell and its right neighbor for g2 with value 0.
- Does not account for unresolved cases (e.g., g1 behavior when value is 1).
- Changes are applied simultaneously using the original board state; intermediate steps are not tracked.

Current observations and environment feedback always override this skill.