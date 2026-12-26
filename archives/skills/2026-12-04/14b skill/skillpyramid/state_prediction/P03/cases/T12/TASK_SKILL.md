# Predict Glyph Click Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for glyph-based puzzles where clicking a cell toggles its value and potentially affects neighbors based on the clicked cell's value (0 or 1).

## Possible Strategies
Apply glyph-specific transition rules based on clicked cell's value, using neighbor toggling patterns derived from abstract schema and instance-specific skills.

## Retrieved Lessons
- **glyph-value-neighbor-toggle-pattern**: Value-dependent neighbor toggling mechanism for glyphs. For g2, clicking a cell with value 1 toggles itself and specific neighbors (left/up).
- **state-prediction-p03-h17**: For g2 in P03, if value is 1, toggle above and itself; if value is 0, toggle left and itself.
- **state-prediction-p03-h05**: Conflicting evidence for g2, but toggling itself is consistent.

## Execution Checklist
1. **Identify clicked cell**: Button C (row 1, column 3), glyph g2, value 1.
2. **Apply glyph-specific rule**: 
   - For g2 with value 1, toggle itself and its left/up neighbors.
   - Since C is in row 1, up neighbor is out of bounds. Toggle left (B) and itself (C).
3. **Clip at boundaries**: No changes beyond board edges.
4. **Apply changes simultaneously** using original board state.

## Cautions
- Requires explicit knowledge of glyph-specific rules not provided in context.
- Assumes no chained clicks or secondary effects beyond initial toggle.
- Boundary clipping must be strictly enforced for edge cells.

Current observations and environment feedback always override this skill.