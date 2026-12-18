# Board State Prediction for g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell using value-dependent transition rules with neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (0)
2. Apply g3 transition rule: flip cell only when value is 0
3. Calculate simultaneous updates using original board state

## Retrieved Lessons
- Use glyph-specific rules from board-transition-rules-g1-g2-g3
- Apply rules using original board state before click
- Handle boundary conditions for edge cells

## Execution Checklist
- Verify clicked cell is E (row 2, column 2) with value 0
- Confirm glyph is g3 (as per tile layout)
- Apply rule: flip cell only (no neighbor interactions)
- Maintain other cells unchanged
- Output new board state with only E flipped

## Cautions
- Assumes rules are defined for g3
- Requires accurate neighbor identification
- No chained effects or intermediate rewards

Current observations and environment feedback always override this skill.