# g2 Cell Click Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with known pre-click value (0) using glyph transition rules.

## Possible Strategies
1. Confirm the clicked cell (A) is g2 glyph with pre-click value 0
2. Apply g2 transition rules for 0-value cell to determine state changes
3. Calculate new board state using original board values

## Retrieved Lessons
- **state-prediction-p05-g2-toggle**: Toggles g2 cell state regardless of value
- **state-prediction-p05-h07**: g2 toggles itself when value is 0; toggles itself and right neighbor when value is 1
- **state-prediction-p05-h17**: g2 toggles itself without affecting neighbors

## Execution Checklist
1. **Verify Glyph**: Confirm cell A is g2 (from initial observation)
2. **Check Value**: Confirm pre-click value is 0 (from task instruction)
3. **Apply Rule**: Toggle cell A (0 → 1) using g2 toggle logic
4. **Preserve Neighbors**: Leave all other cells unchanged
5. **Final State**: New board state is 111110010

## Cautions
- Assumes transition rules are consistent across all g2 cells
- Requires exact pre-click value confirmation
- No chained interactions or delayed effects
- Must use original board state for simultaneous updates

Current observations and environment feedback always override this skill.