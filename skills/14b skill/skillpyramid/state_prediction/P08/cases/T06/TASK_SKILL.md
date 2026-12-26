# Predict Next State for Instance P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for board transitions in instance P08 after clicking a cell with a specific glyph.

## Possible Strategies
1. Identify the clicked cell's glyph and value from the board state
2. Apply the glyph-specific transition rule (self-flip, neighbor-flip, or column-flip)
3. Apply changes simultaneously using the original board state

## Retrieved Lessons
- **state-prediction-p08-h12** provides detailed rules for g1, g2, and g3 with neighbor effects
- **state-prediction-p08-h11** confirms g1 and g2 rules for 0-values and g3's self-flip behavior
- **state-prediction-p08-h17** adds column-flip behavior for g1 when clicking 0-values

## Execution Checklist
1. **Identify clicked cell** (B in this case) and its **glyph (g1)** and **value (0)**
2. **Apply glyph-specific rule**:
   - For **g1 with value 0**: Flip **self only** (per h12 and h11)
   - For **g1 with value 1**: Flip **self and down-left neighbor** (per h12)
   - For **g2**: Flip **self only** regardless of value (per h11 and h14)
   - For **g3 with value 0**: Flip **self only** (per h11 and h14)
   - For **g3 with value 1**: Flip **self only** (per h11 and h14)
3. **Boundary clipping** - ignore out-of-bounds neighbors
4. **Simultaneous updates** - use original board values for all calculations
5. **No chained clicks** - only apply the single click's effect

## Cautions
- **Rule conflicts**: Multiple skills suggest different behaviors for g1 (self-only vs column-flip). Use the most specific evidence (h12's down-left neighbor rule for g1=1, self-only for g1=0)
- **Unobserved cases**: g1=1 behavior and g2/g3 neighbor effects are untested in some skills
- **Environment feedback**: Always override with current observation if rules conflict with actual behavior

Current observations and environment feedback always override this skill.