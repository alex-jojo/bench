# Valve Action Prediction for Water Level Adjustment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels of tanks A, B, C, D after opening a specific valve (V1, V2, or V3) based on predefined deterministic rules for each valve-comparison state (HIGH, EQUAL, LOW).

## Possible Strategies
Use the valve-comparison-adjustment-pattern framework to:
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the left and right tanks of the valve
3. Apply the predefined level adjustments for the observed comparison state
4. Clamp negative values to zero

## Retrieved Lessons
- **valve-comparison-adjustment-pattern**: Provides the general framework for deterministic water level changes based on valve-comparison states.
- **state-prediction-tk03-h19**: Confirms that V1's LOW case increases B by 1 and decreases D by 1. While HIGH case rules are untested, this skill provides a consistent structure for applying valve-specific rules.
- **state-prediction-tk03-h18**: Observes that for V1's HIGH case, A increases by 1 while other tanks remain unchanged. This pattern is corroborated by evidence from trajectory H03.

## Execution Checklist
1. **Identify the valve's assigned tanks**:
   - V1: Tanks A and B
   - V2: Tanks B and C
   - V3: Tanks C and D

2. **Compare the left and right tanks**:
   - For V1: Compare A (left) and B (right)
   - Given: A = 6, B = 2 → A > B → **HIGH**

3. **Apply the valve's predefined level adjustments**:
   - Based on **state-prediction-tk03-h18** and **state-prediction-tk03-h03**, for V1's HIGH case:
     - Increase A by 1
     - No change to B, C, or D

4. **Clamp negative values to zero**:
   - No tank levels fall below zero in this case

5. **Update all tank levels simultaneously**:
   - A: 6 + 1 = **7**
   - B: 2 + 0 = **2**
   - C: 8 + 0 = **8**
   - D: 9 + 0 = **9**

## Cautions
- Adjustment patterns are task-specific and must align with benchmark rules; no explicit action commands are available for execution.
- Rules for untested comparison states (e.g., V1's HIGH case in some skills) are inferred from limited evidence and may require further validation.
- Always clamp negative levels to zero after adjustments.

Current observations and environment feedback always override this skill.