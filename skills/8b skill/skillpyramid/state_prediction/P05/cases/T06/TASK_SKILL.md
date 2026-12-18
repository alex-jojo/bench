# Board State Prediction for g3 Click (P05)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell (button D) with value 1, applying transition rules based on original board state and neighbor interactions.

## Possible Strategies
1. Confirm the clicked cell (D) has glyph g3 and value 1
2. Apply g3 transition rules: flip cell and right neighbor (E) when value is 1
3. Use original board state (001111011) for simultaneous updates
4. Handle boundary conditions (no right neighbor for column 3)

## Retrieved Lessons
- For g3 with value 1: flip cell and right neighbor using neighbor_table_00_01_10_11
- Use original board state for all calculations
- Ignore out-of-bound neighbors (e.g., rightmost column)

## Execution Checklist
- Verify clicked cell D has glyph g3 and value 1
- Check right neighbor E exists (column 2)
- Apply flip to D (1→0) and E (1→0) using original values
- Maintain other cells unchanged (A=0, B=0, C=1, F=1, G=0, H=1, I=1)
- Confirm final state: 001001011

## Cautions
- Assumes no chained effects or intermediate rewards
- Requires original board state for accurate calculation
- Boundary cells (column 3) have no right neighbor

Current observations and environment feedback always override this skill.