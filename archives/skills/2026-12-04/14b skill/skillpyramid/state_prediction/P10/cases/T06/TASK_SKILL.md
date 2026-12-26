# Predict Board State After g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 1 on a 3x3 grid, applying glyph-specific transition rules and simultaneous updates.

## Possible Strategies
Apply the g3 transition rule for value 1: toggle only the clicked cell. Use the original board state for all calculations and clip changes at boundaries.

## Retrieved Lessons
- **toggle-cell-value**: Provides foundation for value manipulation logic (flipping 0 ↔ 1 for the clicked cell).
- **state-prediction-p10-h14**: Demonstrates handling of g3/I cell with value 1 (untested but inferred to toggle self).
- **state-prediction-p10-h05**: Confirms that g3 cells with value 1 toggle themselves to 0.

## Execution Checklist
1. **Verify clicked cell value**: Confirm the clicked cell (I) has value 1 from the original board state "000011011".
2. **Apply g3 rule for value 1**: Toggle the clicked cell (I) from 1 → 0 using [reuse skill: toggle-cell-value | when: cell value is 1 | provides: toggle to 0].
3. **Leave other cells unchanged**: No neighbor cells are affected for g3 clicks on value 1.
4. **Clip changes at boundaries**: No out-of-bounds modifications required (I is at column 3, no right neighbor).
5. **Generate new board state**: Replace the clicked cell's value in the original board state.

## Cautions
- No explicit rules for g3 cells with value 1 in some retrieved skills, but majority evidence supports self-toggle.
- Must apply changes to the original board state before any updates.
- Boundary clipping is enforced (no modifications beyond grid limits).

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: toggle-cell-value | when: the workflow needs toggle-cell-value | provides: Toggle the value of the clicked cell between 0 and 1]