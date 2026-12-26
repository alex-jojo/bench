# Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank level changes when a valve opens by leveraging standardized comparison-based adjustments for V1/V2/V3 valves.

## Possible Strategies
1. Identify the valve (V2) and its connected tanks (B and C)
2. Confirm the comparison type (LOW) between B (2) and C (5)
3. Apply V2's LOW adjustment rule: decrease B by 1, increase C by 1
4. Clamp values to ensure no tank level drops below zero

## Retrieved Lessons
- Use standardized logic from valve-comparison-adjustment for LOW comparisons
- Apply simultaneous adjustments to connected tanks (B and C)
- Maintain non-negative values through zero-clamping

## Execution Checklist
- Verify V2 connects B and C tanks
- Confirm B (2) < C (5) for LOW comparison
- Decrease B by 1 (2 → 1)
- Increase C by 1 (5 → 6)
- Maintain A (9) and D (4) unchanged
- Ensure all values are non-negative

## Cautions
- Only apply V2's adjustment logic
- Ensure simultaneous changes to B and C
- Verify zero-clamping for all tanks
- Do not modify tanks not connected to V2

Current observations and environment feedback always override this skill.