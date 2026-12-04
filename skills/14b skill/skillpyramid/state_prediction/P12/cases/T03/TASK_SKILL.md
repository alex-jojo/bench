# Predict Board State for Instance P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (B) with glyph g1 and value 0 in instance P12 using glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors, using the original board state to compute simultaneous changes. For g1, toggle the clicked cell and potentially the cell below if value is 1 (based on partial evidence).

## Retrieved Lessons
- **cell-toggle**: Fundamental operation to flip a cell's value between 0 and 1.
- **state-prediction-p12-h11**: Glyph-specific rules where g1 toggles itself if value is 0, and itself + below cell if value is 1.
- **state-prediction-p12-h12**: Confirmed g2 and g3 rules, but g1 remains unresolved in some contexts.
- **state-prediction-p12-h03**: Inferred that g1 on value 1 flips the cell below, but value 0 is unobserved.

## Execution Checklist
1. **Identify clicked cell**: Button B (row 1, column 2) with value 0.
2. **Apply cell-toggle**: Flip B from 0 → 1 using [reuse skill: cell-toggle | when: cell click | provides: base value inversion].
3. **Check glyph-specific rules for g1**:
   - If value is 0: Toggle only the clicked cell (no neighbor effects).
   - If value is 1: Toggle the clicked cell and the cell below (row+1, same column) if it exists.
4. **Clip changes at board boundaries**: Ensure no out-of-bounds modifications.
5. **Apply all changes simultaneously**: Use the original board state to compute updates.

## Cautions
- **g1 on value 0**: No explicit evidence for neighbor effects, but partial rules suggest only self-toggle.
- **g1 on value 1**: May flip the cell below, but this is unconfirmed for the current task.
- **Boundary conditions**: Ensure no wrap-around or out-of-bounds modifications.
- **Unresolved cases**: g1 rules for value 0 may require further observations, but current data implies self-toggle only.

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: cell-toggle | when: the workflow needs cell-toggle | provides: Toggle the clicked cell's value between 0 and 1]