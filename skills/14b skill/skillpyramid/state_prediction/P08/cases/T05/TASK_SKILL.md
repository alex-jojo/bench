# Predict Board State for Instance P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for a 3x3 grid with glyph-specific transition rules when clicking a specific cell

## Possible Strategies
1. Identify the clicked cell's glyph and value
2. Apply glyph-specific transition rules based on value (0 or 1)
3. Update board state using neighbor tables if applicable

## Retrieved Lessons
- From state-prediction-p08-h12: 
  - g3 rules: When clicking a g3 cell, if value is 1, flip self and right neighbor; if 0, flip self only
  - Boundary clipping: Ignore out-of-bounds neighbors
  - Simultaneity: Apply changes based on original board state

- From state-prediction-p08-h06: 
  - Transition rules depend on original cell value
  - Changes are applied simultaneously using original state

- From state-prediction-p08-h14: 
  - Prediction methodology: Toggle clicked cell's value and leave others unchanged unless neighbor rules apply

## Execution Checklist
1. Identify clicked cell (H) and its glyph (g3)
2. Confirm original value of clicked cell (1)
3. Apply g3 transition rule for value 1:
   - Flip self (H) from 1 → 0
   - Flip right neighbor (I) from 1 → 0
4. Leave all other cells unchanged
5. Construct new board state string

## Cautions
- Only apply neighbor effects if explicitly stated in rules
- Always use original board state for calculations
- Ignore out-of-bounds neighbors (e.g., right of I)
- No chained clicks or intermediate rewards

Current observations and environment feedback always override this skill.