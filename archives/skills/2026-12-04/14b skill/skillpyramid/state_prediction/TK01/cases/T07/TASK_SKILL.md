# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels [A, B, C, D] after opening a specific valve (V1, V2, or V3) based on initial levels and comparison state (HIGH, EQUAL, LOW) between the valve's assigned tanks.

## Possible Strategies
1. Identify valve's assigned tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. Determine comparison state between assigned tanks
3. Apply valve-specific change rules for the detected comparison state
4. Update all tank levels simultaneously with zero-clamping

## Retrieved Lessons
- From **valve-action-abstraction-tk01**: Valve operations depend on comparison state between assigned tanks and follow fixed change patterns.
- From **state-prediction-tk01-h06**: EQUAL comparison triggers +1 to the right tank (e.g., V1: B+1 when A=B).
- From **state-prediction-tk01-h03**: V1 EQUAL increases B by 1 while keeping other tanks unchanged.

## Execution Checklist
1. Confirm valve assignment:
   - V1 connects A and B
2. Verify comparison state:
   - Given as "EQUAL" in this task
3. Apply V1 EQUAL rule:
   - B increases by 1
   - A, C, D remain unchanged
4. Clamp levels to zero if needed (not required here)
5. Calculate final levels:
   - A: 6 (unchanged)
   - B: 6 + 1 = 7
   - C: 4 (unchanged)
   - D: 7 (unchanged)

## Cautions
- This solution assumes EQUAL comparison for V1 follows the pattern observed in h06 and h03 (B+1 only).
- No evidence exists for HIGH/Low cases for V1 in this context.
- All changes apply atomically to all tanks.

Current observations and environment feedback always override this skill.