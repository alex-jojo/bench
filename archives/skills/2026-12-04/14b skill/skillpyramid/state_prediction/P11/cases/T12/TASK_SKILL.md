# State Prediction for g1 Click on 0-Value Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3×3 board state after clicking a g1 glyph on a cell with value 0, using glyph-specific transition rules and simultaneous updates.

## Possible Strategies
1. Toggle the clicked cell (g1) from 0 → 1
2. Toggle the cell directly below the clicked cell (if within bounds)
3. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **cell-toggle**: Core mechanism for inverting cell values (0 ↔ 1)
- **state-prediction-p11-h14**: Confirmed that clicking g1 on 0 toggles itself and the cell below
- **state-prediction-p11-h13**: Verified that g1 on 0 affects the cell directly below (e.g., clicking F toggled I)

## Execution Checklist
1. **Verify initial state**: Confirm board is "000101000" (A=0, B=0, C=0, D=1, E=0, F=1, G=0, H=0, I=0)
2. **Identify clicked cell**: Button B (row 1, column 2) with value 0
3. **Apply g1 transition rule for 0**:
   - Toggle B (0 → 1)
   - Toggle cell below B (E, row 2, column 2) from 0 → 1
4. **Clip at boundaries**: No out-of-bounds cells to modify
5. **Simultaneous update**: Use original board state (E=0) for calculation
6. **Final state**: 0 1 0 1 1 1 0 0 0 → "010111000"

## Cautions
- Only applies when clicking g1 on value 0 (not tested for g1 on 1)
- No chained clicks or additional transformations
- Boundary clipping ensures no out-of-grid modifications

Current observations and environment feedback always override this skill.