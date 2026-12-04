# Glyph State Conditional Toggle for Instance P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in Instance P02's 3x3 grid using glyph-specific transition rules based on the cell's pre-click value (0/1).

## Possible Strategies
Apply the shared glyph-state-conditional-toggle logic with instance-specific rules:
- Toggle the clicked cell's value (0 ↔ 1)
- For g1: Only toggle the cell below if original value was 1
- For g3: Only toggle the cell to the right if original value was 1
- For g2: No neighbor effects regardless of value
- All changes apply simultaneously using the original board state

## Retrieved Lessons
- Core toggle logic from [glyph-state-conditional-toggle](#) handles value inversion and boundary clipping
- Instance-specific application pattern from [state-prediction-p02-h18](#) ensures proper glyph rule application

## Execution Checklist
1. Confirm clicked cell (A) has glyph g1 and original value 0
2. Toggle clicked cell's value (0 → 1)
3. Check if g1 with original value 0 triggers neighbor effects (no effect)
4. Apply changes to original board state: 
   - A: 0 → 1
   - No other cells affected
5. Format final state as 9-character string in A-B-C-D-E-F-G-H-I order

## Cautions
- Only applies to single-click operations
- Does not handle multi-step interactions or chained effects
- Requires explicit glyph rules (no neighbor effects for g1 with original value 0)
- Assumes no intermediate rewards or completion signals

Current observations and environment feedback always override this skill.