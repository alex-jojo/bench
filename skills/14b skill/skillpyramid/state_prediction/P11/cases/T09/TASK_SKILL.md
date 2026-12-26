# State Prediction for g1 Click on 1-Value Cell in Instance P11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 1 in instance P11, applying glyph-specific toggle rules with simultaneous updates.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and original value (1)
2. Apply the shared toggle operation to the clicked cell
3. Determine neighbor interactions based on glyph-specific rules
4. Apply changes simultaneously using original board state

## Retrieved Lessons
- **cell-toggle-self**: Toggle mechanism for individual cells (0↔1)
- **state-prediction-p11-h04**: For g1 on 1, neighbor interactions are untested but may involve down neighbor
- **state-prediction-p11-h17**: For g1 on 1, flip the down neighbor (if exists) or right neighbor (if boundary)

## Execution Checklist
1. Confirm the clicked cell is F (position 6) with value 1
2. Toggle clicked cell F using [reuse skill: cell-toggle-self] (1→0)
3. Determine neighbor: 
   - For g1 on 1, flip down neighbor (I, position 9) if within bounds
4. Apply changes simultaneously using original board state
5. Clip at board boundaries (no out-of-bounds updates)
6. Leave all other cells unchanged

## Cautions
- Neighbor interaction rules for g1 on 1 are untested but inferred from partial evidence
- Always use original board state for simultaneous updates
- Do not assume chained clicks or additional neighbor interactions
- Boundary checks required for down neighbor (I is valid for F)

Current observations and environment feedback always override this skill.