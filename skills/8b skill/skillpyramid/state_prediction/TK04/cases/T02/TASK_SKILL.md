# Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts how opening a valve affects four tanks (A, B, C, D) based on comparisons between connected tanks, applying simultaneous adjustments and ensuring non-negative levels.

## Possible Strategies
1. Confirm valve-tank assignments (V1 connects A-B, V2 connects B-C, V3 connects C-D)
2. Evaluate comparison state between connected tanks using before levels
3. Apply simultaneous level adjustments based on comparison result
4. Enforce zero-bound constraints for all tanks

## Retrieved Lessons
- When comparison is EQUAL between connected tanks, both tanks increase by 1
- Adjustments happen simultaneously for all connected tanks
- Zero-bound constraint: set any negative level to 0
- Only specified valve is active; others remain unchanged

## Execution Checklist
- Verify valve connects tanks A and B (V1)
- Check initial levels: A=2, B=2 (EQUAL comparison)
- Apply EQUAL adjustment: A+1=3, B+1=3
- Maintain C=1, D=2 (not connected to V1)
- Confirm all levels ≥0 (no clamping needed)

## Cautions
- No executable actions required - purely predictive calculation
- Ensure correct tank pairing for each valve (V1=A-B, V2=B-C, V3=C-D)
- Zero-bound constraint applies to all tanks regardless of valve connection

Current observations and environment feedback always override this skill.