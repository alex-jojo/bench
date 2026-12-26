# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in a 3x3 grid based on glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and original value.
2. Apply the glyph's transition rule (self-flip, neighbor-flip, or conditional).
3. Update the board state using original values and clipping at boundaries.
4. Ensure all changes are applied simultaneously without chained effects.

## Retrieved Lessons
- **state-prediction-p01-h18**: 
  - g1: If original value is 1, flip only the clicked cell. If 0, flip the cell and its down neighbor (if within bounds).
  - g2: Always flip the clicked cell and its right neighbor (if within bounds).
  - g3: Always flip the clicked cell and its right neighbor (if within bounds).
- **state-prediction-p01-h16**: 
  - g1: Flips only itself regardless of value (conflict resolved by prioritizing h18's conditional rules).
- **state-prediction-p01-h11**: 
  - g2/g3: Edge-based neighbor behavior inferred (but h18's rules are more explicit).

## Execution Checklist
1. **Identify the clicked cell** (button A) and its **glyph** (g1) and **original value** (1).
2. **Apply the rule for g1 with value 1**: 
   - Flip only the clicked cell (A).
   - Do not affect any neighbors.
3. **Update the board state**:
   - Original board: `1 1 1 0 1 1 0 1 0` (A-I).
   - After flipping A (1→0): `0 1 1 0 1 1 0 1 0`.
4. **Verify boundaries**: No neighbors affected (no down neighbor for A in row 1).

## Cautions
- Do not assume neighbor effects unless explicitly stated in the rule.
- Ensure all changes are applied using the **original board state**.
- This skill assumes the rules from `state-prediction-p01-h18` are correct and complete for this instance.

Current observations and environment feedback always override this skill.