# Predict Glyph Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next state of a 3×3 board after clicking a specific cell with a known glyph and pre-click value, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and pre-click value
2. Apply glyph-specific transition rules based on the pre-click value
3. Update affected cells using the original board state for simultaneous changes
4. Clip changes at grid boundaries and avoid chained clicks

## Retrieved Lessons
- **cell-toggle**: Toggle operations use original board state for simultaneous updates
- **state-prediction-p11-h14**: Glyph transition rules depend on both glyph type and pre-click value
- **state-prediction-p11-h11**: g3 transitions require checking both row/column position and cell value

## Execution Checklist
1. **Identify clicked cell**: Button A (row 1, column 1) with glyph g3 and value 1
2. **Apply glyph-specific rules**:
   - For **g3** with value **1**: Toggle the clicked cell itself (0 ↔ 1)
   - No neighbor changes for g3 when value is 1 (based on conflicting evidence, but prioritizing most consistent rule)
3. **Update board state**:
   - Original state: 100100011 → A=1, B=0, C=0, D=1, E=0, F=0, G=0, H=1, I=1
   - After toggling A: 000100011
4. **Verify**:
   - Only cell A changed from 1 to 0
   - No other cells modified (per most consistent rule for g3 with value 1)

## Cautions
- Transition rules may vary by glyph and value; cannot assume uniform neighbor patterns across glyphs
- Conflicting evidence exists for g3 behavior when value is 1 (some trajectories show right neighbor toggling)
- Always apply changes simultaneously using the original board state before the click

Current observations and environment feedback always override this skill.