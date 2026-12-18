# Predict Board State for P06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a cell with glyph g1 when the clicked cell's value is 0, following value-dependent neighbor interaction rules.

## Possible Strategies
1. **Identify Glyph and Value**: Confirm the clicked cell (G) has glyph g1 and value 0.
2. **Apply g1 Rules for 0 Value**: Flip the clicked cell and its right neighbor (H).
3. **Simultaneous Updates**: Use the original board state (111001001) to compute changes without chaining effects.
4. **Boundary Handling**: Ignore out-of-bounds neighbors (no down neighbor for G).

## Retrieved Lessons
- **cell-flipping-with-glyph-value-neighbor-interaction**: For g1 with value 0, flip cell and right neighbor.
- **state-prediction-p06-h17**: Apply shared operation for P06 instance with glyph-specific rules.

## Execution Checklist
- **Verify Glyph**: Confirm G has glyph g1.
- **Check Value**: Ensure G's value is 0 before the click.
- **Flip Cell**: Toggle G from 0 → 1.
- **Flip Right Neighbor**: Toggle H from 0 → 1.
- **Preserve Others**: Keep all other cells (A, B, C, D, E, F, I) unchanged.
- **Output Result**: New state is 111001111.

## Cautions
- **Original State Only**: Use the initial board (111001001) for all calculations.
- **No Chained Clicks**: Apply changes simultaneously; do not iterate updates.
- **Boundary Clipping**: Ignore neighbors outside the 3x3 grid (e.g., no down neighbor for G).

Current observations and environment feedback always override this skill.