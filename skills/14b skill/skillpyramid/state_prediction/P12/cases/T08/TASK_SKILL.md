# State Prediction for P12 g2 Click on 0-Value Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 0 in instance P12, following glyph-specific transition rules

## Possible Strategies
Apply the g2-specific transition rule for 0-value clicks: toggle only the clicked cell itself, using the cell-toggle operation as the base mechanism

## Retrieved Lessons
- **cell-toggle**: Provides the fundamental mechanism for toggling cell values between 0 and 1
- **state-prediction-p12-h11**: Defines glyph-specific rules, including that g2 cells with value 0 only toggle themselves
- **state-prediction-p12-h12**: Confirms that for g2 cells with value 0, only the clicked cell is toggled (no neighbor effects)

## Execution Checklist
1. Confirm the clicked cell is g2 and has value 0 (as per the initial observation)
2. Apply [reuse skill: cell-toggle] to flip the clicked cell's value from 0 to 1
3. Ensure no neighbor cells are modified (boundary clipping applies automatically)
4. Apply all changes simultaneously using the original board state

## Cautions
- This rule only applies to g2 cells with value 0. For g2 cells with value 1, different neighbor toggling rules apply
- Always use the original board state for simultaneous computation, not intermediate states
- Boundary clipping ensures no out-of-bounds modifications occur

Current observations and environment feedback always override this skill.