# Predict Board State After g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell with a known pre-click value (0 or 1) using value-dependent toggle rules and boundary clipping.

## Possible Strategies
1. Confirm clicked cell (E) is g2 with pre-click value 1
2. Apply g2 transition rules: value 1 toggles itself only
3. Calculate neighbor cell modifications (none for this case)
4. Enforce boundary clipping (not needed for central cell E)
5. Generate post-click board state using original values

## Retrieved Lessons
- Use value-dependent toggling for g2: 0 toggles self and above, 1 toggles self only
- Apply changes simultaneously using original board state
- Clip at boundaries when accessing edge cells

## Execution Checklist
- Verify clicked cell (E) has glyph g2 and pre-click value 1
- Toggle cell E from 1 to 0 (no neighbor changes)
- Maintain all other cells at their original values
- Confirm no boundary clipping needed for central cell
- Output final board state as 011101011

## Cautions
- Same glyph may have different effects based on pre-click value
- Changes must be applied simultaneously using original board state
- Edge cells require boundary clipping (not applicable here)
- Unresolved cases: g2/3 behavior for state 1 and edge cases may vary

Current observations and environment feedback always override this skill.