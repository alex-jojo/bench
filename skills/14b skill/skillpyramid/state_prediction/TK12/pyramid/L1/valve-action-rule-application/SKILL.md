---
name: valve-action-rule-application
description: |
  Apply predefined delta vectors to water levels based on tank comparisons when opening a valve.
---

### Valve Action Rule Application  

**Purpose**  
Determine the effect of opening a valve by comparing the levels of its connected tanks, then apply a predefined delta vector to update all four tanks' levels simultaneously.  

**When to Use**  
When a valve is opened, and the system needs to predict the resulting water levels based on the comparison (HIGH, EQUAL, or LOW) between the connected tanks.  

**Inputs / Expected Context**  
- Current water levels in tanks [A, B, C, D]  
- The specific valve being opened (V1, V2, or V3)  
- A rule table mapping valve-comparison-case pairs to delta vectors  

**Workflow**  
1. Identify the specified valve (V1, V2, or V3) and its connected tanks.  
2. Compare the levels of the connected tanks to determine the comparison case (HIGH, EQUAL, or LOW).  
3. Retrieve the corresponding delta vector from the rule table for the valve and comparison case.  
4. Apply the delta vector to all four tanks simultaneously, clamping any negative values to zero.  

**Verification**  
- Confirm that the updated levels match the expected changes for the given valve and comparison case.  
- Ensure no tank level falls below zero after applying the delta.  

**Constraints / Guardrails**  
- Only one valve is opened at a time.  
- Delta vectors are specific to the valve and comparison case; do not assume universal rules across valves.  
- Unobserved comparison cases (e.g., EQUAL for a valve with no tested examples) should not be assumed.  

**Output**  
- Updated water levels [A', B', C', D'] after applying the valve's delta vector based on the comparison state.
