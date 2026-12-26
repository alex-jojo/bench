# Predict Board State After Clicking g1 on Instance P03

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 1 on instance P03, applying the transition rules for g1.

## Possible Strategies
Apply the transition rule for glyph g1 when clicked on 1: flip the clicked cell, its right neighbor, and its down neighbor (clipping at boundaries).

## Retrieved Lessons
- **state-prediction-p03-h04**: Confirms that clicking g1 on 1 flips the clicked cell, its right, and its down neighbors.
- **state-prediction-p03-h08**: Provides direct evidence of this behavior (e.g., clicking B (g1) on 1 flipped B, C, and E).
- **state-prediction-p03-h17**: Notes that g1 on 1 affects right and down neighbors, consistent with other rules.

## Execution Checklist
1. **Identify the clicked cell**: Button B (row 1, column 2) with glyph g1 and value 1.
2. **Apply the g1 rule for value 1**:
   - Flip the clicked cell (B).
   - Flip the right neighbor (C).
   - Flip the down neighbor (E).
3. **Clip at boundaries**: All affected cells (B, C, E) are within the 3x3 grid.
4. **Update the board** using original values:
   - Original board: `111101110` → A=1, B=1, C=1, D=1, E=0, F=1, G=1, H=1, I=0.
   - After flipping: B=0, C=0, E=1.
5. **Generate new board state**: `100111110`.

## Cautions
- This rule applies only to g1 clicked on 1. Other glyphs (g2, g3) have different rules.
- Ensure no chained clicks or simultaneous updates beyond the original board state.
- Boundary clipping is already handled in this case (no out-of-bounds neighbors).

Current observations and environment feedback always override this skill.