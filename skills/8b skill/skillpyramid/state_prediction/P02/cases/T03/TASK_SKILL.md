# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying glyph-specific transition rules to a clicked cell in the P02 benchmark.

## Possible Strategies
1. Identify the glyph of the clicked cell (g2 for button D)
2. Determine the transition rule for g2 when the clicked cell is 0
3. Apply the rule to update the clicked cell and affected neighbors using the original board state
4. Generate the new board state by applying all changes simultaneously

## Retrieved Lessons
- **toggle-cell**: Flip the clicked cell's value (0↔1) without affecting neighbors
- **state-prediction-p02-h20**: For g2 glyphs, always toggle the clicked cell itself
- **state-prediction-p02-h07**: g2 toggles the cell and its neighbors, but evidence shows only self-toggle for value 0

## Execution Checklist
1. **Identify Glyph**: Button D has glyph g2
2. **Check Value**: Clicked cell D is 0
3. **Apply Rule**: For g2 with value 0, toggle the cell itself (0→1)
4. **Update State**: Only cell D changes from 0 to 1
5. **Generate New State**: Original board 011011011 → new state 011111011

## Cautions
- Rules depend on original board state before click
- Neighbor updates use original clicked value (0) and neighbor values
- Apply changes simultaneously to all affected cells
- g2 rules may vary based on clicked value (0 vs 1)

Current observations and environment feedback always override this skill.