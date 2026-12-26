# Predict Glyph Transition for P04 Instance

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Board-state prediction for P04 instance when clicking a specific glyph with known value

## Possible Strategies
1. Identify the clicked cell's glyph and value
2. Apply glyph-specific transition rules from retrieved skills
3. Calculate new board state using original values and simultaneous updates

## Retrieved Lessons
- **state-prediction-p04-h08** confirms g3 toggles itself and left neighbor (if exists)
- **state-prediction-p04-h13** validates g3 behavior for both 0 and 1 values
- **state-prediction-p04-h06** clarifies boundary handling (no out-of-bounds changes)

## Execution Checklist
1. Confirm clicked cell is E (row 2, column 2) with value 0
2. Identify glyph g3 and apply rule: toggle self and left neighbor (D)
3. Use original board state (001100100) for calculations
4. Update D (1→0) and E (0→1) simultaneously
5. Leave other cells unchanged (A-I except D and E)

## Cautions
- Rules depend on both glyph and cell value
- Always use original board state for calculations
- Leftmost column cells (A, D, G) have no left neighbor
- No chained reactions or intermediate rewards

Current observations and environment feedback always override this skill.