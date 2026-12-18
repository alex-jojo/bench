# Predict Board State After g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g2 glyph cell with value 1 using value-dependent transition rules on a 3x3 grid.

## Possible Strategies
1. Confirm clicked cell (E) has glyph g2 and value 1
2. Apply g2 transition rules for value 1: flip itself and up neighbor
3. Calculate new state using original board values and rule-based neighbor interactions
4. Apply changes to all affected cells simultaneously

## Retrieved Lessons
- For g2 glyph with value 1: flip itself and up neighbor (if exists)
- Use original board values for all calculations
- Apply changes simultaneously to all affected cells

## Execution Checklist
- Verify clicked cell E has glyph g2 and value 1
- Identify up neighbor of E (cell D)
- Flip value of clicked cell E (1 → 0)
- Flip value of up neighbor D (1 → 0)
- Keep all other cells unchanged
- Combine results into new board state

## Cautions
- Ensure rules are applied simultaneously with original state
- Verify neighbor existence before applying effects
- No chaining or sequential updates - all changes are simultaneous

Current observations and environment feedback always override this skill.