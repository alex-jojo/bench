# Predict Board State After G1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with value 1, applying value-dependent neighbor interactions using the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and value (1)
2. Apply g1 transition rules: flip cell, right, and down neighbors
3. Handle boundary conditions (ignore out-of-bounds neighbors)
4. Apply changes simultaneously using the original board state

## Retrieved Lessons
- **cell-flipping-with-glyph-value-neighbor-interaction**: For g1 with value 1, flip cell, right, and down neighbors
- **state-prediction-p06-h17**: Requires original board state for simultaneous updates
- **boundary handling**: Edge cells ignore out-of-bounds neighbors

## Execution Checklist
1. **Verify Glyph**: Confirm clicked cell I has glyph g1
2. **Check Value**: Confirm cell I value is 1 before click
3. **Identify Neighbors**: 
   - Right neighbor (none - column 3)
   - Down neighbor (none - row 3)
4. **Apply Flipping**:
   - Flip cell I (1 → 0)
   - Ignore right/down neighbors (out of bounds)
5. **Simultaneous Update**: Apply changes using original board state 010111001
6. **Validate Output**: New state should be 010111000

## Cautions
- Ensure all updates use the original board state (010111001)
- Do not trigger chained clicks
- Clip at board boundaries (no right/down neighbors for cell I)
- Confirm neighbor interactions match g1 rules for value 1

Current observations and environment feedback always override this skill.