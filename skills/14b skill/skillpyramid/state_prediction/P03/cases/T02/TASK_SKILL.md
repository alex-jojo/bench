# Predict Board State After Clicking g2 in Instance P03

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell in a 3x3 grid with specific transition rules

## Possible Strategies
Apply the confirmed g2 transition rule: flipping only the clicked cell regardless of its value (0 or 1). Use the original board state for simultaneous updates and boundary clipping.

## Retrieved Lessons
- state-prediction-p03-h15 confirms g2 only affects the clicked cell (no neighbor changes) based on multiple observed examples (A, C, F clicks)
- state-prediction-p03-h04 confirms g2 always flips only the clicked cell regardless of value
- state-prediction-p03-h05 contains conflicting information about g2 but is overridden by more consistent evidence in h15

## Execution Checklist
1. Verify the clicked cell is g2 (button F in this case)
2. Confirm the clicked cell's value is 1 (from initial observation)
3. Apply the g2 rule: flip only the clicked cell (F) from 1 → 0
4. Leave all other cells unchanged
5. Maintain original board state for simultaneous updates
6. Clip at board boundaries (not needed here as F is within bounds)

## Cautions
- Do not apply neighbor effects for g2 (contrary to some retrieved skills)
- Only use confirmed rules from state-prediction-p03-h15
- Ensure all changes are applied simultaneously using original values
- Ignore untested or conflicting information from other skills

Current observations and environment feedback always override this skill.