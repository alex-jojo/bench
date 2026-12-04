# Predict Glyph Transition for Instance P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in instance P12, applying glyph-specific transition rules based on the cell's pre-click value (0 or 1).

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on the cell's pre-click value (0 or 1), using the `cell-toggle` operation for base value inversion.

## Retrieved Lessons
- **cell-toggle**: Provides base mechanism for value toggling (0 ↔ 1) of the clicked cell.
- **state-prediction-p12-h12**: Demonstrates handling of glyph-based state transitions, specifically for g2 and g3.
  - For **g2**: If the clicked cell is 0, toggle only itself. If the cell is 1, toggle itself, the cell above (if exists), and the cell to the left (if exists).
  - For **g3**: Toggle only itself regardless of value.
- **state-prediction-p12-h11**: Contains glyph-specific transition knowledge for g1/g2/g3, with emphasis on value-dependent neighbor toggling for g2.

## Execution Checklist
1. **Identify the clicked cell's glyph and pre-click value**:
   - Clicked cell: **E** (row 2, column 2), glyph: **g2**, pre-click value: **0**.

2. **Apply glyph-specific transition rules**:
   - For **g2** with value **0**: Toggle only the clicked cell (E) using [reuse skill: cell-toggle | when: cell is clicked | provides: base value inversion].

3. **Clip changes at board boundaries**:
   - No neighbor cells are affected (only E is toggled).

4. **Apply all changes simultaneously using the original board state**:
   - Original board state: `111101110` (A=1, B=1, C=1, D=1, E=0, F=1, G=1, H=1, I=0).
   - After toggling E (0 → 1), new board state: `111111110`.

5. **Verify the result**:
   - Only E's value has changed from 0 to 1.
   - No other cells are modified.
   - Changes are applied simultaneously using the original board state.

## Cautions
- Transition rules are **glyph-specific** and **value-dependent**. Ensure accurate mapping of glyph rules from retrieved skills.
- **Do not assume** neighbor effects for g2 when the clicked cell is 0.
- **Do not apply** rules for unobserved cases (e.g., g1 on 0, g2 on 1, g3 on 1) unless explicitly supported by evidence.

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: cell-toggle | when: the workflow needs cell-toggle | provides: Toggle the clicked cell's value between 0 and 1]