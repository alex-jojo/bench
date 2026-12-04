# Valve Action Prediction for Water Level Adjustment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve (V1, V2, or V3) based on deterministic rules tied to the comparison state of the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the left and right tanks of the valve to determine the comparison state (HIGH, EQUAL, LOW)
3. Apply the predefined level adjustments for the valve and comparison state
4. Clamp any negative levels to zero

## Retrieved Lessons
- From `valve-comparison-adjustment-pattern`: Valve actions produce deterministic changes based on comparison states, with all changes applied simultaneously.
- From `state-prediction-tk03-h19`: For V3 with EQUAL comparison (C=D), A and C decrease by 1.
- From `state-prediction-tk03-h01`: Confirms V3 EQUAL case reduces A and C by 1.

## Execution Checklist
1. **Identify valve assignment**:
   - V3 is assigned to tanks C and D
2. **Compare C and D**:
   - Initial levels: C=7, D=7 → EQUAL
3. **Apply V3's EQUAL rule**:
   - Decrease A by 1 → 1 → 0
   - Decrease C by 1 → 7 → 6
   - B and D remain unchanged
4. **Clamp negative values**:
   - A=0 (no clamping needed)
5. **Final levels**:
   - A=0, B=9, C=6, D=7

## Cautions
- Rules for untested comparison states (e.g., V3 HIGH) are not assumed.
- Always verify against observed patterns in retrieved skills.
- Negative levels are clamped to zero as per task constraints.

Current observations and environment feedback always override this skill.