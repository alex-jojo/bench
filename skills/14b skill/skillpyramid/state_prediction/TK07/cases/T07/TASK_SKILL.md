# Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A-D after opening a specific valve (V1, V2, or V3), based on the comparison state (HIGH/EQUAL/LOW) between assigned tanks.

## Possible Strategies
Evaluate the comparison state between assigned tanks for the specified valve, apply pre-defined level changes for that valve-comparison pair, and clamp negative results to zero.

## Retrieved Lessons
- **state-prediction-tk07-h08**: For V3 (C-D) EQUAL, increases B and C by 1 each (observed in step 1).
- **valve-comparison-state-evaluator**: Determines the comparison state (HIGH/EQUAL/LOW) between assigned tanks for the specified valve.

## Execution Checklist
1. **Identify Valve Assignment**  
   - V3 is assigned to tanks C (left) and D (right).

2. **Evaluate Comparison State**  
   - Current levels: C = 8, D = 8 → Comparison state is EQUAL.

3. **Apply Valve-Specific Rules**  
   - For V3 with EQUAL state:  
     - Increase B by 1 (from 7 → 8)  
     - Increase C by 1 (from 8 → 9)  
     - A and D remain unchanged.

4. **Clamp Negative Values**  
   - No negative values in this case.

5. **Return Updated Levels**  
   - Final levels: [8, 8, 9, 8].

## Cautions
- Rules for unobserved comparison states (e.g., V3 HIGH or LOW) are not generalized.
- Only the specified valve (V3) is activated; other valves remain inactive.
- Ensure changes are applied simultaneously across all tanks.

Current observations and environment feedback always override this skill.