# Predict Board State After g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g2 glyph cell with value 1, applying value-dependent neighbor interactions from the transition rules.

## Possible Strategies
1. Confirm the clicked cell (D) has glyph g2 and value 1
2. Apply g2's value-1 rule: flip itself and up neighbor (cell A)
3. Calculate new values using original board state: 100110011 → 000010011

## Retrieved Lessons
- g2 value-1 rule: flip clicked cell and up neighbor (if exists)
- Use original board state for all calculations
- Boundary cells ignore non-existent neighbors

## Execution Checklist
- Verify clicked cell D has glyph g2 and value 1
- Flip cell D (1→0) and up neighbor A (1→0)
- Keep all other cells unchanged
- Output new board state: 000010011

## Cautions
- Ensure no chaining or sequential updates - all changes are simultaneous
- Confirm boundary handling for cells with no up neighbor (not applicable here)
- Use original board state for all calculations