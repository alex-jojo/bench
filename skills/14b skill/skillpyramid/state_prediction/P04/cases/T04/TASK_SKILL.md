# Predict G3 Click Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for a 3x3 board with glyphs g1, g2, g3 following glyph-specific rules.

## Possible Strategies
Apply glyph-specific rules using original board state, considering clicked cell value and neighbor relationships. For g3, flip the clicked cell and its left neighbor (if in bounds) when clicked on 0, based on observed patterns in H11 trajectory.

## Retrieved Lessons
- **state-prediction-p04-h11** provides clear evidence that clicking a g3 cell with value 0 flips the clicked cell and its left neighbor (e.g., clicking C (g3, 0) flipped C and B).
- **state-prediction-p04-h08** shows g3 flips clicked cell and cell above, but this conflicts with H11's left-neighbor rule.
- **state-prediction-p04-h20** notes g3 rules for 0 are untested, but H11's evidence takes precedence here.

## Execution Checklist
1. **Map initial board state**: Convert "100101001" to 3x3 grid:
   - Row 1: A=1, B=0, C=0
   - Row 2: D=1, E=0, F=1
   - Row 3: G=0, H=0, I=1
2. **Identify clicked cell**: Button C (row 1, column 3, glyph g3, value 0)
3. **Apply g3 rule for 0**: Flip clicked cell (C) and left neighbor (B)
   - Original values: C=0, B=0
   - New values: C=1, B=1
4. **Clip at boundaries**: No left neighbor for column 1, but B exists (column 2)
5. **Update board state**: All changes apply simultaneously using original values
   - New board: A=1, B=1, C=1, D=1, E=0, F=1, G=0, H=0, I=1 → "111101001"

## Cautions
- Conflicting rules for g3 exist in retrieved skills (e.g., H08 vs. H11). H11's evidence for g3 on 0 is prioritized here.
- Assumes no chained reactions or additional effects beyond explicit rules.
- Boundary checks are critical (e.g., no left neighbor for column 1).

Current observations and environment feedback always override this skill.