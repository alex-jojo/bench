# Glyph-Driven State Prediction for g1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a glyph g1 cell, applying transition rules to the clicked cell and its neighbors.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and original value (1).
2. Apply the g1 transition rule: flip the clicked cell's value (1 → 0).
3. No neighbors are affected (as per g1 rules for value 1).

## Retrieved Lessons
- **glyph-driven-state-transition-management**: Apply glyph-specific rules to the clicked cell and its neighbors using the original board state.
- **state-prediction-p06-h09**: For g1, no neighbors are affected when the cell is 1.

## Execution Checklist
- **Identify the clicked cell**: Button I (row 3, column 3) with glyph g1.
- **Check the clicked cell's value**: 1.
- **Apply g1 rule**: Flip the clicked cell from 1 → 0.
- **No neighbor effects**: Since I is the rightmost cell, no neighbors exist to affect.

## Cautions
- Exact neighbor_table values for g1 are required; missing rules may lead to incorrect predictions.
- Ensure the clicked cell is g1 and its value is 1 before applying the rule.
- No chained clicks or delayed updates are allowed.

Current observations and environment feedback always override this skill.