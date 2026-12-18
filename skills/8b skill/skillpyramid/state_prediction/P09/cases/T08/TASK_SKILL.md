# Predict Board State for P09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a button with glyph g3 in the P09 instance, applying transition rules and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (1) from the observation.
2. Apply the g3 transition rule: flip the clicked cell regardless of its value.
3. Ensure no neighbor interactions are applied for g3 as per the rules.
4. Generate the new board state using the original values and the rule's effect.

## Retrieved Lessons
- **g3 Rule**: Always flip the clicked cell (regardless of value) without affecting neighbors.
- **Boundary Handling**: Neighbors outside the grid are ignored.
- **Simultaneous Updates**: All changes are applied using the original board state.

## Execution Checklist
- **Verify Clicked Cell**: Confirm button H (row 3, column 2) has glyph g3 and value 1.
- **Apply Rule**: Flip H from 1 to 0. No changes to neighbors.
- **Construct New State**: Use original values for all cells except H, which becomes 0.

## Cautions
- Ensure no unintended neighbor interactions are applied (g3 does not affect neighbors).
- Validate that all updates use the original board state, not intermediate changes.
- Confirm the clicked cell's value matches the observation (1 in this case).

Current observations and environment feedback always override this skill.