# Glyph State Conditional Toggle for P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state for instance P02 by applying glyph-specific toggle rules based on the clicked cell's pre-click value (0/1) and position.

## Possible Strategies
Apply the shared glyph-state-conditional-toggle logic with P02-specific glyph rules:
- g1: Toggle cell below if original value was 1
- g3: Toggle cell to the right if original value was 1
- g2: No neighbor effects regardless of value

## Retrieved Lessons
- The shared glyph-state-conditional-toggle skill handles core toggle logic with boundary clipping and simultaneous updates
- For g1 cells with original value 1, neighbor toggles apply to the cell directly below (as seen in H19 trajectory)
- All changes must be applied to the original board state before any updates

## Execution Checklist
1. Confirm clicked cell A has glyph g1 and original value 1
2. Toggle clicked cell A from 1 → 0
3. Apply g1 rule: Toggle cell below (D) from 1 → 0
4. Leave all other cells unchanged
5. Combine results to form new board state: 000111101

## Cautions
- Only applies to single-click operations
- Does not handle multi-step interactions
- Boundary clipping prevents out-of-bounds toggles (no cell below for bottom row)
- Rules apply only to original board state before any changes

Current observations and environment feedback always override this skill.