# Valve Action Prediction (TK07)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A-D after opening a specific valve (V1, V2, or V3), based on the comparison state (HIGH/EQUAL/LOW) between assigned tanks.

## Possible Strategies
Use valve-specific rules for tank level adjustments based on comparison states (HIGH/EQUAL/LOW) between connected tanks, applying fixed changes to all four tanks simultaneously.

## Retrieved Lessons
- **state-prediction-tk07-h11**: Applies tank level changes for V1/V2/V3 based on pre-defined rules for comparison states.
- **valve-comparison-state-evaluator**: Evaluates relative tank states (HIGH/EQUAL/LOW) for valve actions.
- **state-prediction-tk07-h05**: Predicts tank level changes for specific valve actions based on comparison states.

## Execution Checklist
1. **Evaluate Comparison State**  
   Use the `valve-comparison-state-evaluator` to determine the comparison state (HIGH/EQUAL/LOW) between the assigned tanks for the specified valve.  
   - For V3 (C-D): Compare C and D. Given [C=7, D=7], the state is **EQUAL**.

2. **Apply Valve-Specific Rules**  
   For **V3** with **EQUAL** state:  
   - **Rule**: Increase B and C by 1 each (based on `state-prediction-tk07-h11`).  
   - **Changes**:  
     - A: 9 → 9 (unchanged)  
     - B: 5 → 6 (+1)  
     - C: 7 → 8 (+1)  
     - D: 7 → 7 (unchanged)  

3. **Clamp Negative Values**  
   Ensure no tank level drops below zero. All changes are valid here.

4. **Return Updated Levels**  
   Final levels: **[9, 6, 8, 7]**

## Cautions
- Valve-specific change rules are fixed but may not be explicitly defined in all scenarios. Assume rules from observed cases (e.g., `state-prediction-tk07-h11` for V3 EQUAL).
- Ensure non-negative level enforcement after all adjustments.
- If no rule exists for a specific comparison state, the skill may not be applicable.

Current observations and environment feedback always override this skill.