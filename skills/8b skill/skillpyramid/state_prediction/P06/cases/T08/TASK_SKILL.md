# Predict Board State After G1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g1 and value 0, applying transition rules and neighbor interactions based on the original board state.

## Possible Strategies
1. Confirm the clicked cell (E) has glyph g1 and value 0
2. Apply g1 transition rules for value 0: flip cell and right neighbor
3. Use original board state for simultaneous updates
4. Generate new board state with calculated changes

## Retrieved Lessons
- For g1 glyph with value 0: flip cell and right neighbor
- Use original board state for all updates
- Apply changes simultaneously to avoid chained effects

## Execution Checklist
- Verify clicked cell E is g1 with value 0
- Identify right neighbor of E (cell F)
- Flip cell E (0→1) and neighbor F (1→0) using original values
- Maintain other cells unchanged
- Combine results into new board state

## Cautions
- Ensure all updates use pre-click values
- Only affect specified neighbors (right for g1 value 0)
- Do not apply additional rules beyond specified interactions

Current observations and environment feedback always override this skill.