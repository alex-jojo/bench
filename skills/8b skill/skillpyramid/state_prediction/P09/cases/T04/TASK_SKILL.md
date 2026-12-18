# Predict Board State for P09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a button in instance P09 using glyph transition rules.

## Possible Strategies
1. Identify the glyph of the clicked button (I is g1).
2. Confirm the clicked cell's original value (1).
3. Apply the g1 rule: flip the clicked cell only.
4. Compute the new board state using the original values.

## Retrieved Lessons
- **g1 Rule**: Clicking a g1 cell with value 1 flips itself only. No neighbor interactions.
- **Boundary Handling**: Neighbors outside the grid are ignored (e.g., no right neighbor for I).

## Execution Checklist
- **Verify Clicked Cell**: Confirm button I (g1) has value 1.
- **Apply Rule**: Flip I from 1 to 0. No neighbor changes.
- **Compute New State**: Original state 011111011 → new state 011111010.

## Cautions
- Ensure no chained clicks or delayed effects.
- Use original values for all calculations.
- Ignore out-of-bounds neighbors (e.g., right of I).

Current observations and environment feedback always override this skill.