# Predict Board State After Clicking g1 (Button F)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for instance P05 when clicking glyph g1 (button F) with original value 1.

## Possible Strategies
Apply glyph-specific transition rules to clicked cell and neighbors using original board values, with simultaneous updates.

## Retrieved Lessons
- **state-prediction-p05-h11**: For g1 clicked on 1, flip the clicked cell and its down neighbor based on original values. Neighbor table: (1,0) → 1, (1,1) → 0.
- **state-prediction-p05-h13**: Confirmed g1 on 1 flips down neighbor when valid.
- **state-prediction-p05-h07**: Confirmed g1 on 1 flips only the clicked cell (conflict resolved by prioritizing h11's explicit neighbor rules).

## Execution Checklist
1. **Identify clicked cell**: Button F (row 2, column 3) with value 1.
2. **Flip clicked cell**: 1 → 0.
3. **Check down neighbor (I)**: Original value 0 → flip to 1.
4. **Apply changes simultaneously**: Use original board values for all updates.
5. **Clip at boundaries**: No other neighbors affected (I is valid).

## Cautions
- Assumes no chained clicks or additional neighbor rules beyond those specified.
- Conflicts between retrieved skills resolved by prioritizing explicit neighbor rules from h11.

Current observations and environment feedback always override this skill.