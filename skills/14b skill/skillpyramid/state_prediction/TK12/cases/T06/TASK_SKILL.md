# Valve Action Prediction for TK12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A, B, C, D after opening a specified valve (V1, V2, or V3) based on comparison states (HIGH, LOW, EQUAL) of the connected tank pair.

## Possible Strategies
1. Identify the valve's connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Evaluate the comparison state of the connected tanks
3. Apply the valve-specific delta rules for the observed comparison state
4. Clamp negative values to zero

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison-states**: Valve behavior is determined by tank comparison states (HIGH, LOW, EQUAL) and predefined delta rules.
- **state-prediction-tk12-h10**: Observed rules for V2 when B > C (HIGH) include A+1, B-1, C=0, D-1.
- **state-prediction-tk12-h07**: V2 when B > C (HIGH) increases A by 1, decreases B by 1, decreases D by 1.
- **state-prediction-tk12-h09**: V2 when B < C (LOW) increases C by 1, decreases D by 1.

## Execution Checklist
1. **Identify valve and connected tanks**:
   - V2 connects tanks B and C
2. **Compare levels of connected tanks**:
   - Before: B = 1, C = 1 → EQUAL
3. **Apply valve-specific delta rules for EQUAL state**:
   - No explicit rules for V2 EQUAL in retrieved skills
   - Assume no change occurs for EQUAL state (based on lack of evidence for changes)
4. **Clamp negative values to zero**:
   - All values remain non-negative

## Cautions
- No explicit rules for V2 EQUAL in retrieved skills; assumption made based on lack of evidence for changes
- Untested scenarios may have different behaviors
- Ensure all changes are applied simultaneously

Current observations and environment feedback always override this skill.