# Glyph Click State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in a 3x3 grid with glyphs (g1/g2/g3) where toggling depends on the clicked cell's pre-click value.

## Possible Strategies
Apply glyph-specific transition rules based on cell value, toggle neighbors using original board state, and compute simultaneous updates. Prioritize higher-level schema rules over instance-specific observations when conflicts arise.

## Retrieved Lessons
- **glyph-value-neighbor-toggle-pattern**: Higher-level schema where g1 toggles itself and right/down neighbors only if value is 1, g2 toggles itself and left/up neighbors only if value is 1, and g3 toggles itself regardless of value.
- **state-prediction-p03-h15**: Observed that clicking g1 with value 1 toggles itself, right, and down neighbors (clipped at boundaries).
- **value-dependent-neighbor-toggle-schema**: Confirms value-dependent neighbor toggling with glyph-specific rules.

## Execution Checklist
1. **Identify the clicked glyph** (g1, g2, or g3) and its **pre-click value** (0 or 1).
2. **Apply the glyph-specific rule**:
   - **g1**: Toggle itself and right/down neighbors **only if value is 1**.
   - **g2**: Toggle itself and left/up neighbors **only if value is 1**.
   - **g3**: Toggle itself **regardless of value** (no neighbor effects).
3. **Clip changes at board boundaries** (no out-of-bounds toggles).
4. **Apply all changes simultaneously** using the original board state before the click.

## Cautions
- Rules apply **independently of the goal** and **remaining clicks**.
- Neighbor effects are **value-dependent** and **glyph-specific** (e.g., g1 ≠ g2).
- **Do not assume** neighbor effects for untested cases (e.g., g1 on 0, g2 on 0).
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.