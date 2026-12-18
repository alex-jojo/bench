# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 0, applying glyph-specific transition rules with neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and original value (0)
2. Apply g2's rule for value 0: flip itself and left neighbor (if exists)
3. Calculate new state using original board values
4. Ensure boundary clipping for non-existent neighbors

## Retrieved Lessons
- Use value-dependent neighbor interactions for glyph-specific rules (from board-transition-rules-g1g2g3)
- Apply simultaneous updates using original board state
- Ignore out-of-bounds neighbors during boundary clipping

## Execution Checklist
- Confirm clicked cell is D (row 2, column 1) with value 0
- Identify glyph as g2
- Check left neighbor (non-existent due to column boundary)
- Flip clicked cell (D) from 0 to 1
- Leave all other cells unchanged
- Verify final state matches calculated values

## Cautions
- Ensure no chained updates or sequential operations
- Verify boundary handling for cells at edges
- Double-check neighbor interactions based on original values
- No changes to unmentioned cells

Current observations and environment feedback always override this skill.