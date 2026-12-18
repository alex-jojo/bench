---
name: state-prediction-tk07-h08
description: |
  Determines valve-comparison-case and delegates delta-vector-application to valve-delta-application
---

### Skill: Valve Comparison Case Determination

**Purpose**  
Identify the comparison case (HIGH/EQUAL/LOW) for a specified valve based on tank levels, then delegate delta-vector application to the shared skill `valve-delta-application`.

**When to Use**  
- When a valve (V1, V2, or V3) is specified to open.  
- When the comparison between its connected tanks (A-B for V1, B-C for V2, C-D for V3) determines the delta vector.  
- When the task requires triggering the shared delta-vector-application skill for standardized updates.  

**Inputs / Expected Context**  
- Current water levels of tanks A, B, C, D in [A, B, C, D] order.  
- Specified valve (V1, V2, or V3) to open.  

**Workflow**  
1. **Determine Comparison Case**:  
   - For the specified valve, compare the levels of its connected tanks:  
     - V1 (A-B): Compare A and B.  
     - V2 (B-C): Compare B and C.  
     - V3 (C-D): Compare C and D.  
   - Classify as HIGH (left > right), EQUAL (left == right), or LOW (left < right).  

2. **Delegate to Shared Skill**:  
   - Trigger the `valve-delta-application` skill with the identified valve and comparison case.  
   - The shared skill applies the predefined delta vector to all four tanks simultaneously.  

**Verification**  
- Confirm the comparison case is correctly identified based on tank levels.  
- Validate that the shared skill is invoked with the correct valve and comparison case.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain inactive.  
- The comparison is strictly between the valve's connected tanks.  
- No partial or delayed application of deltas.  

**Output**  
- Triggers the `valve-delta-application` skill with the valve and comparison case for standardized delta-vector application.  

[reuse skill: valve-delta-application | when: valve-comparison-case | provides: delta-vector-application]
