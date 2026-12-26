# Predict Board State for P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (F) with glyph g3 in instance P08, using glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors using original board values, with simultaneous updates based on clicked cell's pre-click value.

## Retrieved Lessons
- **state-prediction-p08-h11**: Provides glyph-specific transition rules for g1/g2/g3 (g3 toggles self regardless of value, no neighbors affected).
- **state-prediction-p08-h12**: Contains rules for g3 (if cell is 1, flip self and right neighbor; if 0, flip self only).
- **state-prediction-p08-h14**: Includes prediction methodology for glyph-based transitions (self-flip only for all glyphs in observed data).

## Execution Checklist
1. **Identify the clicked cell's glyph and pre-click value**:
   - Button F has glyph g3.
   - Pre-click value of F is 1 (from board "010111110").

2. **Retrieve glyph-specific transition rules**:
   - For **g3**, if the clicked cell is **1**, flip **self** and **right neighbor** (if within bounds).

3. **Determine affected neighbors**:
   - Right neighbor of F (row 2, column 3) is column 4, which is out of bounds (columns 1-3).

4. **Apply transition rules**:
   - Clicked cell (F) is 1 → flip to 0.
   - Right neighbor is out of bounds → no change.

5. **Compute simultaneous updates**:
   - Only F is flipped from 1 → 0.
   - All other cells remain unchanged.

## Cautions
- Conflicting rules exist in retrieved skills (some suggest no neighbor effects for g3, others suggest right neighbor effect when cell is 1). Use the most specific rule (h12) that includes neighbor effects.
- Ensure boundary clipping is applied (ignore out-of-bounds neighbors).
- All changes are applied simultaneously using the original board state.

Current observations and environment feedback always override this skill.