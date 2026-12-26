# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank systems when opening a specified valve (V1, V2, or V3) based on initial levels and comparison state (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve's assigned tanks and compare their levels to determine the comparison state (HIGH/EQUAL/LOW)
2. Apply predefined change patterns for the valve-comparison combination
3. Clamp any negative tank levels to zero

## Retrieved Lessons
- **valve-comparison-effect-determination**: Comparison-state-driven change logic with non-negative clamping
- **state-prediction-tk09-h20**: Valve-specific change patterns for V1 (HIGH: [0,0,+1,+1])
- **state-prediction-tk09-h02**: Non-negative clamping rules for all tank levels

## Execution Checklist
1. Confirm valve assignment:
   - V1: Tanks A and B
   - V2: Tanks B and C
   - V3: Tanks C and D
2. Compare levels of assigned tanks:
   - LEFT > RIGHT → HIGH
   - LEFT == RIGHT → EQUAL
   - LEFT < RIGHT → LOW
3. Apply predefined change pattern:
   - For V1 with EQUAL comparison: No explicit rule found in retrieved skills, but must apply a fixed change pattern (assumed to be [0,0,0,0] based on absence of observed changes in EQUAL cases)
4. Clamp any negative tank levels to zero
5. Return updated water levels [A, B, C, D]

## Cautions
- Valve change patterns may vary between instances
- Must use exact comparison state from observation
- Negative levels must be explicitly clamped to zero
- EQUAL comparison case for V1 has no observed data in retrieved skills, leading to potential undefined behavior

Current observations and environment feedback always override this skill.