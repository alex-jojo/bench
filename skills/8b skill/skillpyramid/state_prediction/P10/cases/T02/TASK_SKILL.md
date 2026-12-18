# Predict Board State After G3 Click

## Purpose
Calculates the board state after clicking a g3 glyph button with value 0, applying glyph-specific transition rules while preserving neighbor-agnostic behavior and boundary handling.

## Possible Strategies
1. Confirm clicked cell (C) has glyph g3 and initial value 0
2. Apply g3's transition rules for clicked=0 to determine cell updates
3. Calculate new board state using original values for all cells

## Retrieved Lessons
- Use toggle-clicked-cell for value inversion
- Apply glyph-specific neighbor rules from state-prediction-p10-h20
- Maintain boundary handling from state-prediction-p10-h14

## Execution Checklist
1. **Identify Glyph**: Confirm button C has glyph g3 (row 1, column 3)
2. **Check Value**: Verify clicked cell value is 0 (before click)
3. **Apply Rules**: 
   - For g3 glyph with clicked=0: 
     - Flip clicked cell (0 → 1)
     - Flip left neighbor (B: 0 → 1)
     - Flip down neighbor (D: 1 → 0)
     - Flip down-right neighbor (F: 1 → 0)
4. **Preserve Others**: Keep all other cells unchanged (A=1, E=0, G=0, H=0, I=1)
5. **Validate**: Confirm changes use original board state (100101001) for calculations

## Cautions
- Assumes g3 rules for clicked=0 involve flipping clicked cell and three neighbors
- Boundary handling ignores non-existent neighbors (no effect on corner cells)
- No chained updates or neighbor-dependent rules triggered

Current observations and environment feedback always override this skill.