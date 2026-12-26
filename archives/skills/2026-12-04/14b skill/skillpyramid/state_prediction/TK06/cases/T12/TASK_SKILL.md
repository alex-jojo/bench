# Valve-Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specific valve (V1, V2, or V3) based on the comparison state of the connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine their relationship (HIGH, EQUAL, LOW)
3. Apply predefined delta changes to all tanks based on the comparison state and valve
4. Clamp any negative tank levels to zero after applying changes

## Retrieved Lessons
- **state-prediction-tk06-h04**: Confirmed that V3's LOW state increases B by 1 and decreases D by 1. EQUAL and HIGH states for V3 are untested.
- **valve-driven-state-prediction-pattern**: Abstract schema for applying valve-specific delta changes based on comparison states.
- **state-prediction-tk06-h08**: Confirmed V3's LOW state behavior (B+1, D-1) and noted that EQUAL and HIGH states for V3 are untested.
- **state-prediction-tk06-h05**: Observed that V3's HIGH state increases B by 1, decreases C by 1, and increases D by 1. EQUAL state is untested.

## Execution Checklist
1. **Identify Valve and Tanks**: Confirm the valve (V3) and its connected tanks (C and D).
2. **Compare Tanks**: Check the comparison state of C and D. Given: C = 5, D = 5 → EQUAL.
3. **Apply Delta Changes**:
   - For V3 EQUAL: No explicit rule in retrieved skills. Assume no change (default) or apply a hypothesis based on pattern extrapolation.
   - If no rule exists, the levels remain unchanged.
4. **Clamp Levels**: Ensure no negative values (not needed in this case).

## Cautions
- **V3 EQUAL Case**: No tested rule exists in the retrieved skills. Default assumption of no change may be incorrect.
- **Unconfirmed Patterns**: If EQUAL states for V3 involve changes (e.g., B+1, C+0, D+0), this would require additional evidence.
- **Environment Feedback**: Always prioritize real-time environment observations over untested assumptions.

Current observations and environment feedback always override this skill.