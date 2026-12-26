# Predict Board State for Instance P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in Instance P04 using glyph-specific transition rules

## Possible Strategies
1. Identify the clicked cell's glyph and value from the board state
2. Apply the glyph's transition rule using original board values
3. Update cells simultaneously while respecting boundary conditions

## Retrieved Lessons
- **g1 Rule**: Flips only the clicked cell regardless of its original value (0→1 or 1→0) with no neighbor effects (state-prediction-p04-h08, h20)
- **g2 Rule**: When clicked with value 0, flips self and right neighbor (if in bounds) (state-prediction-p04-h11, h20)
- **g3 Rule**: When clicked with value 1, flips self and cell above (if in bounds) (state-prediction-p04-h08, h20)

## Execution Checklist
1. Parse board state "000101011" into cells A-I:
   A:0 B:0 C:0 D:1 E:0 F:1 G:0 H:1 I:1
2. Identify clicked cell I (row 3, column 3) with glyph g1 and value 1
3. Apply g1 transition rule:
   - Flip clicked cell I from 1 → 0
   - No neighbor changes required for g1
4. Construct new board state with simultaneous updates:
   A:0 B:0 C:0 D:1 E:0 F:1 G:0 H:1 I:0

## Cautions
- Only g1 rules are fully established for both 0 and 1 values
- g2 and g3 rules have untested cases (especially for 1-values)
- Always use original board values for calculations
- Boundary clipping applies for neighbor operations (no left neighbor for column 1, no cell above row 1)

Current observations and environment feedback always override this skill.