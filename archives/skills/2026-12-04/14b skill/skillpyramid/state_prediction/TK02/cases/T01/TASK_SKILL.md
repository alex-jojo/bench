# Valve State Adjustment Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve, based on the comparison state (LOW, EQUAL, HIGH) between the valve's assigned tanks.

## Possible Strategies
1. Identify valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine comparison state (LOW, EQUAL, HIGH) between assigned tanks
3. Apply valve-specific adjustment rules for that state
4. Clamp any negative levels to zero

## Retrieved Lessons
- From "valve-adjustment-based-on-tank-comparison": General framework for state-based adjustments
- From "state-prediction-tk02-h13": V2 with EQUAL comparison increases C by 1
- From "state-prediction-tk02-h16": Levels must be clamped to zero if negative
- From "state-prediction-tk02-h04": Comparison state determination between assigned tanks

## Execution Checklist
1. Confirm valve assignment:
   - V2 operates on tanks B and C
2. Compare B and C levels:
   - Given [9, 2, 2, 1], B=2 and C=2 → EQUAL
3. Apply V2 adjustment for EQUAL state:
   - Based on h13: Increase C by 1
4. Calculate new levels:
   - A remains 9
   - B remains 2
   - C becomes 3
   - D remains 1
5. Clamp any negative values to zero (not needed here)

## Cautions
- Adjustment patterns are instance-specific; must use exact valve-comparison pairs from training data
- No rules exist for untested scenarios (e.g., V2 with HIGH or EQUAL in some skills)
- Negative levels must be explicitly clamped to zero

Current observations and environment feedback always override this skill.