---
name: valve-action-comparison-based-prediction
description: |
  Abstract pattern for predicting water level changes based on valve actions and tank comparisons.
---

### Valve Action Comparison-Based Prediction

**Purpose**  
This abstract skill outlines the universal process for predicting water level changes when a valve is opened, based on the comparison between its connected tanks and predefined delta rules.

**When to Use**  
When a valve is activated, and the system must predict the resulting water levels by evaluating the comparison state (HIGH, EQUAL, or LOW) between its connected tanks and applying a rule-specific delta vector.

**Inputs / Expected Context**  
- Current water levels [A, B, C, D]  
- The specific valve being opened (V1, V2, or V3)  
- A rule table mapping valve-comparison-case pairs to delta vectors (e.g., V1-HIGH, V2-EQUAL)  

**Workflow**  
1. **Identify the Valve and Connected Tanks**  
   - V1 connects A and B; V2 connects B and C; V3 connects C and D.  

2. **Determine the Comparison Case**  
   - Compare the levels of the connected tanks to classify the state as HIGH (left > right), EQUAL (left = right), or LOW (left < right).  

3. **Apply the Rule-Specific Delta Vector**  
   - Retrieve the predefined delta vector from the rule table for the valve and comparison case.  
   - Apply the delta vector to all four tanks simultaneously.  

4. **Clamp Negative Levels to Zero**  
   - Ensure no tank level falls below zero after applying the delta.  

**Verification**  
- Confirm that the correct comparison case was identified for the valve.  
- Validate that the delta vector matches the rule table entry for the valve and comparison case.  
- Ensure all tank levels are non-negative after clamping.  

**Constraints / Guardrails**  
- Only one valve is opened at a time.  
- Delta vectors are specific to the valve and comparison case; unobserved cases (e.g., EQUAL for V2) must not be assumed.  
- Rule tables must be explicitly defined for each valve and comparison case.  

**Output**  
- Updated water levels [A', B', C', D'] after applying the valve's delta vector based on the comparison state.
