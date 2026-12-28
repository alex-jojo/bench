# Valve Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels after activating a single valve based on predefined rules for tank comparisons.

## Possible Strategies
1. **Identify the valve** specified in the action.  
2. **Determine the comparison_case** by comparing the valve's assigned tanks (e.g., V1: A and B). Use "HIGH", "EQUAL", or "LOW" based on before values.  
3. **Retrieve the delta vector** for the valve and comparison_case from the rule table.  
4. **Apply the delta** to all four tanks:  
   - `next_state[A] = max(0, before[A] + delta[A])`  
   - `next_state[B] = max(0, before[B] + delta[B])`  
   - `next_state[C] = max(0, before[C] + delta[C])`  
   - `next_state[D] = max(0, before[D] + delta[D])`  

## Retrieved Lessons
- **valve-rule-abstract-pattern**: Framework for mapping valve actions to state transitions.  
- **state-prediction-tk12-h18**: Trajectory evidence shows delta values depend on comparison_case.  
- **state-prediction-tk12-h11**: Valve rules are decomposed into tank-specific comparisons.

## Execution Checklist
- **Step 1**: Confirm the valve (e.g., V1, V2, V3).  
- **Step 2**: Compare the valve's assigned tanks (e.g., V1: A and B). Use "HIGH", "EQUAL", or "LOW" based on before values.  
- **Step 3**: Retrieve delta vector for the valve and comparison_case (e.g., V1 with HIGH).  
- **Step 4**: Apply delta to all four tanks:  
  - `next_state[A] = max(0, before[A] + delta[A])`  
  - `next_state[B] = max(0, before[B] + delta[B])`  
  - `next_state[C] = max(0, before[C] + delta[C])`  
  - `next_state[D] = max(0, before[D] + delta[D])`  

## Cautions
- Ensure the valve matches the action.  
- Verify the comparison_case is calculated correctly.  
- Delta values are applied simultaneously, not sequentially.  
- Clamp negative values to zero after all updates.  

Current observations and environment feedback always override this skill.