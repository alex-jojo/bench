# Glyph-Driven State Transition Management

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinates glyph-specific state transitions by applying glyph-driven rules to clicked cells, ensuring consistent behavior across all glyphs and board configurations.

## Possible Strategies
1. Identify the glyph of the clicked cell (g1/g2/g3).
2. Check the clicked cell's value (0 or 1) before the click.
3. Apply glyph-specific rules to update the board state:
   - **g1**: Flip the clicked cell and its right/down neighbors (if they exist).
   - **g2**: Flip the clicked cell and its left/up neighbors (if they exist).
   - **g3**: Flip the clicked cell independently of neighbors.
4. Apply changes simultaneously using the original board state.
5. Clip at boundaries and ignore out-of-bounds neighbors.

## Retrieved Lessons
- **g1**: When clicked on 0, flip the cell and its right/down neighbors (state-prediction-p06-h11).
- **g2**: When clicked on 0, flip the cell and its left/up neighbors (state-prediction-p06-h11).
- **g3**: Flip the cell independently of neighbors (state-prediction-p06-h09).

## Execution Checklist
1. **Locate the clicked cell** (G, row 3, column 1) and confirm its glyph (g1).
2. **Check the clicked cell's value** (0) before the click.
3. **Apply g1 rules**:
   - Flip G (0 → 1).
   - Check right neighbor H (0 → 1) and down neighbor (invalid, ignored).
4. **Update the board** using the original state:
   - New state: 111001111.

## Cautions
- Boundary clipping: Ignore out-of-bounds neighbors (e.g., down for G).
- Simultaneous updates: Apply all changes based on the original board state.
- Glyph-specific variation: g1 affects neighbors when clicked on 0, while g3 does not.
- Terminal reward: 1 if final board matches goal, 0 otherwise.

Current observations and environment feedback always override this skill.