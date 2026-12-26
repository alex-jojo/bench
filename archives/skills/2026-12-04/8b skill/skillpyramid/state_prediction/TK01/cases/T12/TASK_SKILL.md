# Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank level changes when a valve opens by leveraging standardized comparison-based adjustments for V1/V2/V3 valves.

## Possible Strategies
1. Identify the valve (V3 connects C and D)
2. Compare connected tanks (C=2, D=2 → EQUAL)
3. Apply V3's EQUAL comparison adjustment rules:
   - Increase right tank (D) by 1
4. Clamp values to ensure no tank level drops below zero

## Retrieved Lessons
- Use the valve-comparison-adjustment skill for standardized adjustments
- For V3's EQUAL comparison, increase the right tank (D) by 1
- Ensure simultaneous application of changes to connected tanks (C and D)

## Execution Checklist
- Verify valve V3 connects tanks C and D
- Confirm initial levels: C=2, D=2 (EQUAL comparison)
- Apply EQUAL adjustment: D increases by 1 → D=3
- Maintain C=2 (no change for left tank in EQUAL case)
- Ensure all values remain non-negative

## Cautions
- Only apply V3's adjustment rules - other valves remain inactive
- Changes occur simultaneously for connected tanks
- EQUAL comparisons for V3 have been validated in retrieved skills

Current observations and environment feedback always override this skill.