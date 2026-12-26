# Predict Next Board State After Clicking g3 (E)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph (button E) with a known value (0) on a 3x3 grid using transition rules.

## Possible Strategies
1. Identify the clicked cell (E) and verify its value (0)
2. Retrieve glyph-specific transition rules for g3 from retrieved skill h08
3. Apply the "above" stencil to identify affected neighbors (D)
4. Calculate neighbor updates using original values (D:1, E:0)
5. Apply changes simultaneously to original board state

## Retrieved Lessons
- From **state-prediction-p04-h08**: g3 cells flip the clicked cell and the cell above it, regardless of original value (0 or 1). 
  - Example: Clicking E (g3, 1) flipped E and D; clicking E (g3, 0) also flipped E and D.
- From **state-prediction-p04-h11**: g3 rules show consistent behavior of flipping clicked cell and above neighbor, even with different values.

## Execution Checklist
1. Parse initial board state "001100100" into cells A-I:
   - A:0, B:0, C:1, D:1, E:0, F:0, G:1, H:0, I:0
2. Confirm clicked cell E (row 2, column 2) has value 0 and glyph g3
3. Apply g3 transition rule:
   - Flip clicked cell E (0→1)
   - Flip cell above E (D:1→0)
4. Leave all other cells unchanged (A, B, C, F, G, H, I)
5. Construct new board state from updated values

## Cautions
- Only apply the g3 rule from h08 (flips clicked cell and above neighbor), not conflicting rules from other skills
- Do not assume chained clicks or additional effects beyond the observed stencil
- Ensure boundary clipping (no cell above row 1) is respected

Current observations and environment feedback always override this skill.