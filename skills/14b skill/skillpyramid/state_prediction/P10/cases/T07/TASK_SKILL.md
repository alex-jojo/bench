# Predict Board State After g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph on a 0-value cell in a 3x3 grid using glyph-specific transition rules.

## Possible Strategies
Apply the glyph-specific rule for g3 when clicking a 0-value cell: toggle the clicked cell and its left neighbor (if in bounds). Use the original board state for simultaneous updates.

## Retrieved Lessons
- **toggle-cell-value**: Provides foundation for value manipulation (0 ↔ 1).
- **state-prediction-p10-h05**: Demonstrates that clicking a g3 cell with value 0 toggles itself and the left neighbor.
- **state-prediction-p10-h14**: Confirms that g3 cells with value 0 toggle themselves when clicked.

## Execution Checklist
1. **Verify clicked cell value (0) and glyph (g3)**:
   - Original board: `001110110` (A-I: 0 0 1 1 1 0 1 1 0)
   - Clicked cell: I (position 9, value 0, glyph g3)

2. **Apply transition rule for g3 on 0-value cell**:
   - Toggle clicked cell (I) from 0 → 1
   - Toggle left neighbor (H) from 1 → 0 (since column 3 has a left neighbor at column 2)

3. **Construct new board state**:
   - Original board: `0 0 1 1 1 0 1 1 0`
   - Changes: I (0→1), H (1→0)
   - New board: `0 0 1 1 1 0 1 0 1` → `001110101`

4. **Clip changes at board boundaries**:
   - No out-of-bounds neighbors to toggle (I is in column 3, left neighbor H exists)

## Cautions
- Must use the original board state for all calculations (no chained clicks).
- Neighboring cell effects depend on glyph-specific rules (g3 toggles left neighbor when 0).
- Cannot assume transition rules for other glyphs (e.g., g1, g2) in this scenario.

Current observations and environment feedback always override this skill.