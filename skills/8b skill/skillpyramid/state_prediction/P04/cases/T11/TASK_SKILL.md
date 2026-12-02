# Glyph Transition Prediction for Instance P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a cell with glyph g1, g2, or g3, applying state-dependent neighbor toggling and boundary clipping rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g1/g2/g3) and its value (0/1) from the board state
2. Apply glyph-specific transition rules using the original board state
3. Calculate neighbor toggles based on glyph type and cell value
4. Clip changes at boundaries and apply all updates simultaneously

## Retrieved Lessons
- Use state-dependent neighbor toggling for glyphs g1/g2/g3 with boundary clipping
- For g1: Toggle the cell itself (no neighbor effects) regardless of value
- For g2: Toggle cell + right neighbor (if value=1) or cell + left neighbor (if value=0)
- For g3: Toggle cell + left neighbor (if value=1) or cell + right neighbor (if value=0)
- Always use the original board state for simultaneous updates

## Execution Checklist
1. Confirm clicked cell (G) has glyph g1 and value 0 from the before state "010011000"
2. Apply g1 rule: Toggle cell G (position 7) itself
3. Verify no neighbor toggles for g1
4. Maintain all other cells unchanged
5. Output new state with G flipped from 0→1

## Cautions
- g1 always toggles only the clicked cell regardless of value
- Ensure all changes use the original board state for simultaneous updates
- No chained clicks or boundary-extended toggles
- Verify position mapping (A=1, B=2, ..., I=9) for accurate cell identification

Current observations and environment feedback always override this skill.