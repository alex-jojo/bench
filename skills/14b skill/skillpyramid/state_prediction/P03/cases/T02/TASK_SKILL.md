# Glyph-Value-Neighbor Toggle Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph with value-dependent neighbor toggling rules for instance P03.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell's value, propagate changes to neighbors while maintaining original board state for simultaneous updates.

## Retrieved Lessons
- **glyph-value-neighbor-toggle-pattern**: Value-dependent neighbor toggling mechanics (g2 toggles itself and left/up neighbors when value is 1).
- **state-prediction-p03-h17**: Specific rule for instance P03: g2 toggles itself and the cell above (if exists) when value is 1.

## Execution Checklist
1. **Identify the clicked cell** (F, row 2, column 3) and its **pre-click value** (1).
2. **Apply the glyph-specific rule** for g2 with value 1:
   - Toggle **itself (F)**.
   - Toggle the **cell above (C)** if it exists (row 1, column 3).
3. **Clip changes at board boundaries** (no out-of-bounds toggles).
4. **Apply all changes simultaneously** using the original board state.

## Cautions
- Rules are specific to instance P03 and may differ for other instances.
- Neighbor effects depend on the clicked cell's value (1 in this case).
- Do not assume neighbor effects for untested cases (e.g., g2 on 0).

Current observations and environment feedback always override this skill.