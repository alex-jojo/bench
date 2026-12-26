# Predict Next State for P07 g1 Click (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 1 on instance P07, applying the known transition rules

## Possible Strategies
Apply the glyph-specific rule from state-prediction-p07-h08: when g1 is clicked and its value is 1, it flips to 0 and no neighbors are affected

## Retrieved Lessons
- state-prediction-p07-h08: Confirmed that g1 clicks with value 1 only flip the clicked cell (no neighbor changes)
- self-toggle: Indicates potential for cell-value-only changes under specific conditions
- state-prediction-p07-h05: Confirmed g1 always flips self regardless of value (0↔1)

## Execution Checklist
1. Confirm the clicked cell is g1 (button G in this case)
2. Verify the clicked cell's original value is 1 (from input)
3. Apply the rule: flip the clicked cell (G) from 1→0
4. Leave all neighboring cells unchanged (no neighbor updates required)
5. Construct new board state with only the clicked cell changed

## Cautions
- Only applies to g1 cells with value 1 (behavior for g1 with value 0 is unknown)
- Does not account for chained clicks or repeated operations
- Assumes no boundary issues for neighbors (g1 has no neighbor effects)

Current observations and environment feedback always override this skill.