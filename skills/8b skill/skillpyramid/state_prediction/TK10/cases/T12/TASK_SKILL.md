# Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve, applying predefined comparison-based adjustment rules for V1, V2, or V3.

## Possible Strategies
1. Identify the valve connections (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of connected tanks before valve activation
3. Apply valve-specific adjustments based on comparison result (HIGH/EQUAL/LOW)
4. Enforce minimum zero constraint for all tanks

## Retrieved Lessons
- Tank-comparison-adjustment skill defines fixed adjustments for each valve type and comparison state
- V3 (C-D) has no level change when comparison is EQUAL
- All adjustments occur simultaneously with clamping to zero if necessary

## Execution Checklist
- Verify valve type (V3) and tank connections (C-D)
- Confirm comparison result is EQUAL (C=2, D=2)
- Apply no change to tanks C and D
- Maintain unchanged levels for tanks A (9) and B (1)
- Ensure all values remain non-negative

## Cautions
- Assumes predefined rules for all comparison states
- Requires correct mapping of valve connections
- No changes occur for EQUAL comparisons with V3

Current observations and environment feedback always override this skill.