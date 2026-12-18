# Predict Board State After G1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g1 glyph cell with value 0, applying glyph-specific transition rules while preserving the original board state.

## Possible Strategies
1. Confirm the clicked cell (F) has glyph g1 and value 0
2. Apply g1's neighbor update rules using original board state
3. Compute new board state with simultaneous updates

## Retrieved Lessons
- Use the base toggle-clicked-cell operation to flip the clicked cell's value
- For g1, when clicked value is 0: no neighbor interactions (per state-prediction-p11-h16)
- Apply changes simultaneously using original board state (per problem constraints)

## Execution Checklist
- Verify clicked cell F has glyph g1 and value 0
- Toggle clicked cell value (0→1) using base operation
- Leave all neighboring cells unchanged
- Apply changes simultaneously to produce final board state

## Cautions
- Ensure all updates use original board state
- No chained clicks or boundary clipping beyond board limits
- Follow glyph-specific rules for g1 when value is 0

Current observations and environment feedback always override this skill.