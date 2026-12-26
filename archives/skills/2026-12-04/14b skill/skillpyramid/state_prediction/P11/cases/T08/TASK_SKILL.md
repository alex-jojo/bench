# Glyph Transition Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final board state after clicking a specific cell (button B, glyph g1, value 1) on a 3×3 grid with known glyph transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors, using original board state for simultaneous updates.

## Retrieved Lessons
- **cell-toggle**: Toggle mechanism for cell value changes (0 ↔ 1)
- **state-prediction-p11-h14**: Glyph transition rules for g1 (toggle self on 1), g2 (toggle self and right on 0), g3 (toggle self on 1 and right on 0)
- **state-prediction-p11-h13**: Confirmed that clicking g1 with value 1 toggles it to 0 (no neighbor changes)

## Execution Checklist
1. **Identify clicked cell**: Button B (row 1, column 2), glyph g1, value 1
2. **Apply glyph-specific rule for g1 (value 1)**:
   - Toggle clicked cell (B) from 1 → 0
   - No neighbor changes (evidence from H13 shows no additional effects for g1 on 1)
3. **Maintain original board state** for simultaneous calculation
4. **Clip changes at boundaries** (no out-of-bounds modifications)
5. **Do not trigger chained clicks** (single operation only)

## Cautions
- Rules for g1 on 1 are supported by direct evidence (H13 step 3)
- No neighbor changes occur for g1 on 1 (unlike g1 on 0 which affects cell below)
- All changes apply simultaneously using the original board state

Current observations and environment feedback always override this skill.