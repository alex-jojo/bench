# Predict Glyph Impact on Board

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for grid-based puzzles with glyph-dependent toggling rules. Specifically, predicts the board state after clicking a known glyph-cell with a known pre-click value.

## Possible Strategies
Apply glyph-specific transition rules based on cell value, toggling neighbors as per abstracted patterns from retrieved skills. For g2 with value 1, toggle the clicked cell and the cell above it (if exists).

## Retrieved Lessons
- **glyph-value-neighbor-toggle-pattern**: Abstract pattern where g2 toggles itself and specific neighbors (left/up) when value is 1.
- **state-prediction-p03-h17**: Instance-specific rule for g2: if value is 1, toggle the cell above and itself; if 0, toggle left and itself.
- **value-dependent-neighbor-toggle-schema**: High-level schema confirming value-dependent neighbor toggling for g2.

## Execution Checklist
1. **Identify the clicked glyph** (g2) and its **pre-click value** (1).
2. **Apply the glyph-specific rule** for g2 with value 1:
   - Toggle the clicked cell (F) and the cell above it (C).
3. **Clip changes at board boundaries** (no out-of-bounds toggles).
4. **Apply all changes simultaneously** using the original board state before the click.

## Cautions
- Rules apply **independently of the goal** and **remaining clicks**.
- Neighbor effects are **value-dependent** and **glyph-specific** (e.g., g2 ≠ g1).
- **Do not assume** neighbor effects for untested cases (e.g., g2 on 0).

Current observations and environment feedback always override this skill.