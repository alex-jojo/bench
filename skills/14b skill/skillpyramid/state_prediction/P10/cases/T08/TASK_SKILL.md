# Predict Board State After g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final board state after clicking a g2 glyph cell with value 0 in a 3x3 grid, applying the transition rules and clipping at boundaries.

## Possible Strategies
Apply the glyph-specific transition rule for g2 when clicking a 0, using the original board state and clipping at boundaries. Toggle the clicked cell's value and apply changes simultaneously.

## Retrieved Lessons
- **toggle-cell-value**: Provides the base operation to flip a cell's value between 0 and 1.
- **state-prediction-p10-h14**: Indicates that clicking a g2 cell with value 1 toggles itself and the right neighbor, but clicking a 0 is untested.
- **state-prediction-p10-h13**: Suggests that clicking a g2 cell with value 0 toggles only itself.
- **state-prediction-p10-h05**: States that clicking any g2 cell toggles its value regardless of the previous state.

## Execution Checklist
1. **Identify the clicked cell's position and value**:
   - Clicked cell: G (row 3, column 1)
   - Initial value: 0 (from board state "010011011")

2. **Apply the g2 transition rule for value 0**:
   - Toggle the clicked cell (G) from 0 to 1 using [reuse skill: toggle-cell-value | when: cell value is 0 | provides: toggle to 1]
   - No neighboring cells are affected (based on h13 and h05 rules for g2 on 0)

3. **Clip changes at board boundaries**:
   - No right neighbor for column 1 (cell G), so no additional toggles are needed.

4. **Apply all changes simultaneously using the original board state**:
   - Original board: 010011011
   - Updated board: 010011111 (G toggled from 0 to 1)

## Cautions
- Transition rules for g2 on 0 are partially inferred from h13 and h05, but h14 notes they are untested. Assume the simplest rule (toggle self) unless contradicted by evidence.
- No chained clicks or additional operations are triggered.
- Changes are applied simultaneously using the original board state, so intermediate states are not considered.

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: toggle-cell-value | when: the workflow needs toggle-cell-value | provides: Toggle the value of the clicked cell between 0 and 1]