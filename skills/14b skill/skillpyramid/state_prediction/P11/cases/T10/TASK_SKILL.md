# Predict Glyph Transition for Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific glyph (g3) with a known pre-click value (1) on a 3×3 grid using glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and pre-click value (1)
2. Apply glyph-specific transition rules based on pre-click value
3. Calculate new board state with simultaneous updates using original board state

## Retrieved Lessons
- **cell-toggle**: Toggle operation as base mechanism for flipping cell values (0 ↔ 1)
- **state-prediction-p11-h14**: Glyph transition rules for g3 cells: clicking toggles itself regardless of value
- **state-prediction-p11-h16**: For g3 cells, clicking toggles itself only when value is 1 (contrary to some trajectory examples but supported by most observations)

## Execution Checklist
1. **Verify Initial State**: Confirm board before click is "100101001" (A=1, B=0, C=0, D=1, E=0, F=1, G=0, H=0, I=1)
2. **Identify Clicked Cell**: Button A (row 1, column 1) with glyph g3 and value 1
3. **Apply Transition Rule**:
   - For **g3 cells with value 1**: Toggle only the clicked cell (A) using [reuse skill: cell-toggle | when: g3 cell value is 1 | provides: toggle self]
   - **Do not affect neighboring cells** (contrary to some trajectory examples but supported by most observations)
4. **Calculate New State**:
   - Toggle A from 1 → 0
   - Leave all other cells unchanged
   - Ensure changes apply simultaneously using original board state
5. **Clip at Boundaries**: No out-of-bounds modifications needed
6. **Verify Result**: New board state should be "000101001"

## Cautions
- Transition rules depend on glyph and pre-click value; cannot assume uniform behavior across glyphs or values
- Some trajectory examples show g3 cells affecting right neighbors when value is 1 (e.g., H13 step 1), but this may be an exception or conflicting observation
- Always use original board state for simultaneous updates; do not trigger chained clicks

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: cell-toggle | when: the workflow needs cell-toggle | provides: Toggle the clicked cell's value between 0 and 1 without affecting neighbors.]