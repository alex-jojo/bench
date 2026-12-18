# Predict Board State After g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g1 glyph button with value 1 on a 3x3 grid, applying value-dependent neighbor interactions and simultaneous updates.

## Possible Strategies
1. Confirm the clicked cell (F) has glyph g1 and original value 1
2. Apply g1 transition rules for value 1: flip itself and right neighbor
3. Check boundary conditions (no right neighbor exists for column 3)
4. Calculate new board state using original values for all updates

## Retrieved Lessons
- Use glyph-specific rules with value-dependent neighbor interactions from board-transition-rules-g1g2g3
- Apply simultaneous updates using original board state values
- Handle boundary conditions by ignoring non-existent neighbors

## Execution Checklist
- Verify clicked cell F has glyph g1 and value 1
- Apply g1 rule for value 1: flip cell F (1→0) and right neighbor (non-existent)
- Generate new board state with F updated to 0 while keeping other cells unchanged
- Confirm no other cells are affected by the click

## Cautions
- Ensure updates use original board state values, not intermediate changes
- Recognize that boundary cells have limited neighbor interactions
- No chaining or sequential updates - all changes are simultaneous

Current observations and environment feedback always override this skill.