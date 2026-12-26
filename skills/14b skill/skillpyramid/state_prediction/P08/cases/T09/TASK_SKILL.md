# Predict Next State for Instance P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for grid-based transition rules in Instance P08

## Possible Strategies
1. Identify the clicked cell's glyph and original value
2. Apply glyph-specific transition rules using original board state
3. Update affected cells simultaneously while respecting board boundaries

## Retrieved Lessons
- **state-prediction-p08-h11**: Confirms g2 toggles self only when value is 0 (untested for 1)
- **state-prediction-p08-h01**: Provides detailed neighbor rules for g2 (0→self+left, 1→self only)
- **state-prediction-p08-h12**: Contradictory rule stating g2 always toggles self only
- **state-prediction-p08-h14**: Observes self-only toggles for all glyphs in available data

## Execution Checklist
1. **Identify clicked cell** (G at row 3, column 1)
2. **Determine original value** (0 from "011000011")
3. **Apply g2 rules**:
   - If value is 0: flip self and left neighbor (F)
   - If value is 1: flip self only
4. **Update board simultaneously** using original values:
   - Original F = 0 → 1
   - Original G = 0 → 1
   - All other cells remain unchanged
5. **Respect boundaries** (no out-of-bounds changes)

## Cautions
- Conflicting rules exist between retrieved skills for g2 behavior
- h01 suggests neighbor effects for g2 when value is 0
- h12 claims no neighbor effects for g2
- Final decision prioritizes h01's detailed neighbor rules as they align with problem statement's neighbor dependency clause

Current observations and environment feedback always override this skill.