# Board State Prediction for Instance P09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in a 3x3 grid with glyph-based transition rules.

## Possible Strategies
1. Identify the clicked cell's position and glyph
2. Determine the cell's original value (0 or 1)
3. Apply the glyph-specific transition rule
4. Update the board state with simultaneous changes

## Retrieved Lessons
- **g1 Rule**: Flips self and right/down neighbors when value is 1 (from state-prediction-p09-h11)
- **g3 Rule**: Flips self only regardless of value (from state-prediction-p09-h11, h08, h13)
- **Boundary Handling**: Changes are clipped at grid edges (from multiple skills)

## Execution Checklist
1. **Identify clicked cell**: Button H (row 3, column 2)
2. **Determine glyph**: g3
3. **Check original value**: 1 (given in task)
4. **Apply g3 rule**: 
   - Flip clicked cell (H) from 1 → 0
   - No neighbor changes
5. **Construct new board state**:
   - Original: 100011111 (A=1, B=0, C=0, D=0, E=1, F=1, G=1, H=1, I=1)
   - New: 100011101 (H flipped to 0)

## Cautions
- g3 behavior on value=1 is untested in some skills but consistently reported as self-flip
- No neighbor changes for g3 clicks
- Always use original board state for simultaneous updates

Current observations and environment feedback always override this skill.