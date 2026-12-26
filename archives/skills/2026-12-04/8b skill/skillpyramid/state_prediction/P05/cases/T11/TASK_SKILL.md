# Predict Board State for P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 1, applying value-dependent transition rules.

## Possible Strategies
1. Identify the clicked cell (F) and its glyph (g1).
2. Check the cell's value before the click (1).
3. Apply the g1 transition rule for value 1: toggle the cell to the right (if exists).
4. Since F is in column 3 (rightmost), no cell to the right exists; only toggle F itself.
5. Simultaneously update all affected cells using the original board state.

## Retrieved Lessons
- **g1 Rule for Value 1**: Toggle the cell to the right (if within bounds). If no cell exists, only toggle the clicked cell.
- **Simultaneous Updates**: Apply changes based on the original board state before the click.
- **Boundary Handling**: Clip changes at the board edges; no action for out-of-bound neighbors.

## Execution Checklist
- **Verify Clicked Cell**: Confirm the clicked cell is F (row 2, column 3) with glyph g1 and value 1.
- **Apply Rule**: Toggle F (from 1 to 0) since no cell to the right exists.
- **Preserve Other Cells**: Ensure all other cells (A-I) remain unchanged except F.
- **Final State**: New board state is "111110010".

## Cautions
- **Boundary Effects**: No action for edge cells with no neighbors in the specified direction.
- **Simultaneous Updates**: Ensure all changes are applied based on the original board state, not intermediate steps.
- **Glyph-Specific Rules**: Different glyphs (g1, g2, g3) have distinct transition rules; use the correct rule for the clicked glyph.

Current observations and environment feedback always override this skill.