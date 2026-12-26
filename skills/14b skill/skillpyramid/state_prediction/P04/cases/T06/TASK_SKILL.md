# Predict Board State After Clicking g3 on Instance P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell on instance P04 using glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific rules derived from observed trajectories. For g3, flip the clicked cell and its left neighbor (same row, column-1) regardless of the clicked cell's original value (0 or 1).

## Retrieved Lessons
- **state-prediction-p04-h08**: Confirmed that clicking a g3 cell flips the clicked cell and its left neighbor (e.g., clicking E flips E and D). Despite initial description of "cell above," examples consistently show left neighbor updates.
- **state-prediction-p04-h11**: Rules for g3 consistently flip the clicked cell and its left neighbor, regardless of the clicked cell's value.
- **state-prediction-p04-h19**: Observed that clicking g3 on 0 flips the clicked cell and its left neighbor, aligning with h11.

## Execution Checklist
1. **Identify the clicked cell**: Button E (row 2, column 2) with glyph g3.
2. **Determine the clicked cell's original value**: 1 (from board "010111110").
3. **Apply g3 rule**: Flip the clicked cell (E) and its left neighbor (D).
   - Original values:
     - E: 1 → 0
     - D: 1 → 0
4. **Clip at board boundaries**: No changes outside the grid.
5. **Update all cells simultaneously** using the original board state:
   - A: 0, B: 1, C: 0, D: 0, E: 0, F: 1, G: 1, H: 1, I: 0

## Cautions
- **Rule ambiguity**: Some retrieved skills describe g3 as flipping "above" (h08), but examples show "left neighbor" (h11). Prioritize examples over conflicting text descriptions.
- **Unobserved cases**: Rules for g3 clicked on 0 are inferred from h11 and h19 but not explicitly tested in all trajectories.
- **Boundary checks**: Ensure left neighbor exists (e.g., column 1 has no left neighbor). In this case, D is valid (column 1).

Current observations and environment feedback always override this skill.