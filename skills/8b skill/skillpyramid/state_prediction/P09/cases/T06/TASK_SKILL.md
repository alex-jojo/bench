# Predict Board State for P09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a button with glyph g2 when the clicked cell is 0, using transition rules and neighbor interactions.

## Possible Strategies
1. Confirm the clicked button's glyph and value.
2. Apply the g2 transition rule for 0 value: flip itself and the left neighbor.
3. Use the original board state to calculate simultaneous updates.
4. Generate the final board state with boundary clipping.

## Retrieved Lessons
- **glyph-transition-rules-p09**: Apply g2 rules (flip self and left neighbor for 0 value) using original state values. Ignore out-of-bound neighbors and apply changes simultaneously.

## Execution Checklist
- **Verify Clicked Cell**: Confirm button C (row 1, column 3) has glyph g2 and value 0.
- **Apply Rule**: Flip C (0→1) and left neighbor B (0→1) using original values.
- **Generate State**: Update A-I order with simultaneous changes, keeping other cells unchanged.

## Cautions
- Ensure all updates use original board values, not intermediate changes.
- Clip boundary neighbors (e.g., no left neighbor for A).
- Apply changes simultaneously to avoid chained effects.

Current observations and environment feedback always override this skill.