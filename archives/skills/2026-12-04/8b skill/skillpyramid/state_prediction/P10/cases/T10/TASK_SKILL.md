# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 1 using glyph-specific transition rules for simultaneous state updates.

## Possible Strategies
1. Confirm the clicked cell (B) has value 1 from the initial board state "011100110"
2. Apply g1 transition rules: toggle clicked cell and right neighbor (C) since B is not on the left edge
3. Calculate new values using original board state for simultaneous updates
4. Generate the new board state with modified cells

## Retrieved Lessons
- Use toggle-cell-value for base value flipping
- Apply g1 rules: toggle cell and right neighbor for non-left-edge cells
- Maintain original board state for simultaneous updates
- Clip at boundaries (no wrap-around)

## Execution Checklist
- Verify clicked cell B has value 1 (confirmed from "011100110")
- Apply g1 rule: toggle B (1→0) and C (1→0) since B is in column 2 (not left edge)
- Keep all other cells unchanged (D=1, E=0, F=0, G=1, H=1, I=0)
- Combine results into new state: 0 (A) 0 (B) 0 (C) 1 (D) 0 (E) 0 (F) 1 (G) 1 (H) 0 (I)

## Cautions
- Ensure simultaneous updates use original board state
- Respect board boundaries (no wrap-around)
- No chained clicks or partial updates
- Verify neighbor toggling only applies to non-edge cells

Current observations and environment feedback always override this skill.