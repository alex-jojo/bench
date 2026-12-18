# Predict Board State After g3 Click (P07)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell in the P07 benchmark, applying glyph-specific transition rules based on the clicked cell's value and neighbor interactions.

## Possible Strategies
1. **Identify Glyph**: Confirm the clicked cell has glyph g3.
2. **Check Value**: Determine the clicked cell's value (0 or 1).
3. **Apply Rule**: For g3 with value 0, flip the left neighbor based on the rule from `state-prediction-p07-h19`.
4. **Simultaneous Update**: Apply changes using the original board state.

## Retrieved Lessons
- **state-prediction-p07-h19**: For g3, if clicked cell is 0, flip the left neighbor.
- **state-prediction-p07-h10**: g3 rules require explicit value checks and boundary handling.
- **state-prediction-p07-basic-flip**: Provides a reusable cell toggle mechanism for g1/g2, but not directly applicable to g3.

## Execution Checklist
- **Verify Glyph**: Ensure the clicked cell (E) has glyph g3.
- **Confirm Value**: Check the clicked cell (E) value is 0.
- **Locate Neighbors**: Identify the left neighbor of E (D).
- **Apply Rule**: Flip the left neighbor (D) from 0 to 1.
- **Preserve Others**: Keep all other cells unchanged.
- **Final State**: Combine changes with the original board state.

## Cautions
- **Rule Specificity**: The rule for g3 (flip left neighbor on 0) is derived from `state-prediction-p07-h19` and assumes no conflicting rules.
- **Boundary Handling**: Ensure the left neighbor exists (D is valid).
- **No Chained Effects**: Changes are applied simultaneously using the original board state.

Current observations and environment feedback always override this skill.