---
name: state-prediction-tk07-h12
description: |
  Skill that determines valve-comparison cases and delegates delta application to the shared skill
---

### Skill: Valve Comparison Case Determination with Delta Reuse

**Purpose**  
Identify the comparison case (HIGH/EQUAL/LOW) for a specified valve based on tank levels and delegate delta application to the shared `valve-delta-application` skill.

**When to Use**  
- When a valve (V1, V2, or V3) is specified to open.  
- When the task requires determining the comparison case between connected tanks for the valve.  
- When delta vector application is handled by a shared skill.  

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

2. **Delegate Delta Application**:  
   - Use the shared skill `valve-delta-application` to apply the predefined delta vector for the valve and comparison case.  
   - Pass the valve, comparison case, and current tank levels to the shared skill.  

**Verification**  
- Confirm the comparison case is correctly identified.  
- Ensure the shared skill `valve-delta-application` is invoked with the correct parameters.  

**Constraints / Guardrails**  
- Only valid comparison cases (HIGH/EQUAL/LOW) are processed.  
- The shared skill must handle delta vector application for all cases.  
- No partial or delayed application of deltas.  

**Output**  
- Updated water levels of tanks A, B, C, D in [A, B, C, D] order after applying the delta vector.  

[reuse skill: valve-delta-application | when: valve-comparison-case-determined | provides: delta-vector-application]
