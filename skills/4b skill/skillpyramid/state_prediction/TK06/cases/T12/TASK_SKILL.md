# Valve Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specific valve based on comparison cases and fixed delta rules.

## Possible Strategies
1. Identify the target valve (V3 in this case)
2. Determine the comparison case (EQUAL between C and D)
3. Apply the fixed delta vector for the valve and comparison case
4. Clamp all tank levels to zero if necessary

## Retrieved Lessons
- Valve V3's delta vector for EQUAL comparison case is [0, 0, 0, 0] based on observed patterns
- Delta vectors apply simultaneously to all four tanks
- Zero-boundary constraints must be enforced

## Execution Checklist
1. Confirm valve is V3
2. Verify comparison case is EQUAL (C=5, D=5)
3. Apply delta vector [0, 0, 0, 0] to all tanks
4. Clamp all values to zero if negative

## Cautions
- Inconsistent rule examples in training data
- Delta vectors may vary based on specific comparison cases
- Zero-boundary constraints must be enforced for all tanks

Current observations and environment feedback always override this skill.