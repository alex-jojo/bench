# Predict G1 Click Effect for Instance P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 0 in instance P07, applying the known transition rules

## Possible Strategies
Apply the established rule for g1: flip the clicked cell (0→1) and leave all neighbors unchanged, using the original board state for simultaneous updates

## Retrieved Lessons
- From "self-toggle": g1 clicks always toggle the clicked cell without affecting neighbors
- From "state-prediction-p07-h05": Confirmed that clicking g1 on 0 flips it to 1 with no neighbor changes
- From "state-prediction-p07-h08": g1 rules are consistent across multiple observations

## Execution Checklist
1. Confirm clicked cell is I (row 3, column 3) with value 0
2. Apply g1 transition rule: flip clicked cell (0→1)
3. Leave all neighboring cells (H and no other neighbors) unchanged
4. Generate new board state with only I's value changed

## Cautions
- This rule applies only to g1 and 0-value clicks
- No neighbor interactions occur for g1 clicks
- Always use original board state for simultaneous updates

Current observations and environment feedback always override this skill.