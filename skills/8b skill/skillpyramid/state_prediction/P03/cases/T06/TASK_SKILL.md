# Predict Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply glyph-specific transition rules to a clicked cell and predict the resulting board state using the original board configuration.

## Possible Strategies
1. Identify the clicked cell's glyph and value from the original board state
2. Apply glyph-specific transition rules using the original board state
3. Calculate cell updates for the clicked cell and its neighbors
4. Construct the new board state with simultaneous updates

## Retrieved Lessons
- **Glyph g1 Transition Rule**: Clicking a g1 cell toggles its value (0 ↔ 1) and toggles the right neighbor (if within bounds). This rule applies regardless of the clicked cell's initial value.
- **Neighbor Handling**: Use the original board state for all calculations. Clip at board boundaries and keep other cells unchanged.
- **Simultaneous Updates**: Apply all changes based on the original board state before the click.

## Execution Checklist
1. **Identify Glyph**: Confirm the clicked cell (H) has glyph g1
2. **Check Value**: Verify the clicked cell's value is 1
3. **Apply Rule**:
   - Toggle clicked cell (H) from 1 → 0
   - Toggle right neighbor (I) from 0 → 1
4. **Construct New State**: 
   - Keep all cells unchanged except H and I
   - Resulting state: 110010101

## Cautions
- Assumes the g1 transition rule applies as described
- Requires using the original board state for all calculations
- No neighbor interactions are applied beyond explicitly defined rules
- Boundary clipping is automatically handled

Current observations and environment feedback always override this skill.