# Predict Board State After G3 Click

## Purpose
Predicts the board state after clicking a g3 glyph cell with value 0 in a 3x3 grid by applying glyph-specific neighbor interaction rules.

## Possible Strategies
1. Confirm the clicked cell (H) has glyph g3 and pre-click value 0.
2. Apply g3's transition rules using the original board state.
3. Calculate neighbor updates based on (clicked=0, neighbor) pairs.
4. Generate the new board state with all changes applied simultaneously.

## Retrieved Lessons
- **toggle-clicked-cell**: Flips the clicked cell's value (0↔1) as the base operation.
- **state-prediction-p11-h16**: For g3, if clicked value is 0, flip neighboring 1s to 0s.
- **state-prediction-p11-h20**: For g3, if clicked value is 0, flip the clicked cell and its right neighbor.

## Execution Checklist
1. **Verify Clicked Cell**: Confirm H (row 3, column 2) has glyph g3 and pre-click value 0.
2. **Apply Base Toggle**: Flip H from 0 to 1 using the core toggle operation.
3. **Identify Neighbors**: 
   - Up: E (row 2, column 2) = 1
   - Left: G (row 3, column 1) = 0
   - Right: I (row 3, column 3) = 1
   - Down: Out of bounds
4. **Apply Neighbor Rules**: 
   - For g3 with clicked=0, flip neighboring 1s to 0s. 
   - E (1 → 0) and I (1 → 0) are flipped.
5. **Generate New State**: 
   - H becomes 1.
   - E and I become 0.
   - All other cells remain unchanged.

## Cautions
- Assumes rules are applied to the original board state, not updated values.
- Requires exact neighbor_table_00_01_10_11 definitions for g3, which are inferred from the retrieved skills.
- No boundary checks are applied for out-of-bounds neighbors.

Current observations and environment feedback always override this skill.