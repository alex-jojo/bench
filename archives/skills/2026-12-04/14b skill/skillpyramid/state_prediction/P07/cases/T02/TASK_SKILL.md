# State Prediction for g2 Click on 0-Value Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph on a 0-value cell in instance P07, following glyph-specific toggle rules.

## Possible Strategies
Apply the g2 transition rule for 0-value cells: toggle the clicked cell and its right neighbor (if within bounds), using the original board state for simultaneous updates.

## Retrieved Lessons
- **cell-self-toggle**: Core mechanism for 0↔1 value inversion
- **state-prediction-p07-h16**: Glyph-specific rule for g2 (toggle self and right when 0)
- **state-prediction-p07-h10**: Confirmed that g2 toggles self and right neighbor when value is 0

## Execution Checklist
1. **Verify clicked cell value**: Confirm the clicked cell (A) has value 0
2. **Apply g2 rule for 0-value cells**: 
   - Toggle the clicked cell (A) from 0 → 1
   - Toggle the right neighbor (B) from 1 → 0
3. **Boundary clipping**: No right neighbor beyond column 3
4. **Simultaneous update**: Use original board state values for all changes
5. **Unchanged cells**: All other cells (C-I) remain at their original values

## Cautions
- Does not account for unobserved g2 behavior when cell value is 1
- Assumes no chained reactions or additional neighbor effects
- Requires explicit confirmation of the clicked cell's value before applying rules

Current observations and environment feedback always override this skill.