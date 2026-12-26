# Predict Board State After g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph (button E) with a pre-click value of 1, using glyph-specific transition rules and simultaneous updates.

## Possible Strategies
1. Apply the universal cell-value-flip operation to toggle the clicked cell
2. For g2 on 1, apply the rule to flip the clicked cell and its down neighbor
3. Use the original board state for all neighbor updates
4. Clip changes at board boundaries

## Retrieved Lessons
- **cell-value-flip**: Provides the base operation to toggle the clicked cell's value (0↔1)
- **state-prediction-p12-h06**: Demonstrates that for g2 on 1, the clicked cell and its down neighbor are flipped
- **state-prediction-p12-h09**: Confirms that g2 on 1 has no observed evidence but rules for g2 on 0 involve up/right neighbors

## Execution Checklist
1. **Identify the clicked cell**: Button E (row 2, column 2) with glyph g2
2. **Check pre-click value**: The clicked cell value is 1
3. **Apply cell-value-flip**: Toggle E from 1 → 0 using the universal operation
4. **Apply g2 on 1 rule**: Flip the down neighbor (H) based on original value
   - Original H value: 1 → becomes 0
5. **Clip changes**: Ensure no out-of-bounds updates
6. **Apply changes simultaneously**: Use original board state (011111011) for all calculations

## Cautions
- Rules for g2 on 1 are inferred from limited evidence (state-prediction-p12-h06)
- No chained reactions or recursive clicks are triggered
- Neighbor updates depend only on the original board state

Current observations and environment feedback always override this skill.