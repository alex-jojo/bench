# Predict Next Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Board-state-transition-prediction for instance P05, applying glyph-specific rules to compute new board states after a click.

## Possible Strategies
1. Identify the clicked cell's glyph and its pre-click value (0 or 1)
2. Apply the glyph-specific transition rule using the original board state
3. Compute neighbor updates simultaneously using the original values
4. Clip updates at board boundaries and avoid chained clicks

## Retrieved Lessons
- **state-prediction-p05-h13**: Confirms g1's rule for 1-clicks (flips left or below neighbor), but provides no explicit rule for g1 when clicked on 0.
- **state-prediction-p05-h16**: States that clicking g1 on 0 flips only the clicked cell.
- **state-prediction-p05-h06**: Suggests clicking g1 on 0 flips the cell and the cell below (if valid).
- **state-prediction-p05-h07**: Observes that clicking g1 on 0 flips the cell and its down neighbor.

## Execution Checklist
1. **Identify the clicked cell**: Button H (row 3, column 2) with glyph g1 and value 0.
2. **Apply g1 rule for 0**: Based on conflicting evidence, the most consistent rule is:
   - **Flip only the clicked cell** (from state-prediction-p05-h16).
   - **If ambiguity exists**, assume the rule applies to the clicked cell only when no neighbor data is available.
3. **Update the board**: Change H (original value 0) to 1.
4. **No neighbor changes**: No other cells are affected based on the selected rule.

## Cautions
- **Rule ambiguity**: Multiple retrieved skills provide conflicting rules for g1 when clicked on 0. The choice of rule may affect accuracy.
- **Boundary clipping**: Ensure no out-of-bounds updates (e.g., no cell below H in row 3).
- **No chained clicks**: Apply all changes simultaneously using the original board state.

Current observations and environment feedback always override this skill.