# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve based on pre-defined delta vectors tied to comparison cases.

## Possible Strategies
1. Identify the specified valve (V1/V2/V3)
2. Determine comparison case between assigned tanks
3. Lookup delta vector from environment rules
4. Apply simultaneous tank updates
5. Clamp negative values to zero

## Retrieved Lessons
- Valve V2 (B/C) with LOW comparison (B < C) uses delta vector [-1, +1, 0, +1]
- All delta changes occur simultaneously across tanks
- Negative values are clamped to zero
- Comparison cases determine delta vector selection

## Execution Checklist
1. Confirm valve type (V1/V2/V3)
2. Identify assigned tanks for valve
3. Compare left tank to right tank (HIGH/EQUAL/LOW)
4. Lookup delta vector from environment rules
5. Apply delta to all four tanks
6. Clamp values to zero if negative

## Cautions
- This skill assumes delta vectors are pre-defined in environment rules
- Does not handle dynamic rule changes
- Comparison cases must match valve assignment
- Action space is not used as no executable commands are required
- Results are purely predictive and do not interact with environment