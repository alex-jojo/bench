---
name: state-prediction-tk07-h06
description: |
  Determines delta vector for valve-comparison cases and delegates application to reusable skill
---

### Skill: Valve Delta Rules for Comparison Cases  

**Purpose**  
Identify the correct delta vector for a valve's comparison case (HIGH/EQUAL/LOW) and delegate its application to the standardized `valve-delta-application` skill.

**When to Use**  
- When determining the delta vector for a valve (V1, V2, or V3) based on its connected tanks' comparison.  
- When the task requires selecting the appropriate delta vector from predefined rules.  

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

2. **Select Delta Vector**:  
   - Retrieve the predefined delta vector for the valve and comparison case:  
     - **Valve V1 (A-B):**  
       - HIGH (A > B): `[0, -1, +1, 0]`  
       - LOW (A < B): `[0, +1, -1, 0]`  
     - **Valve V2 (B-C):**  
       - EQUAL (B = C): `[-1, 0, 0, +1]`  
       - HIGH (B > C): `[+1, 0, -1, 0]`  
     - **Valve V3 (C-D):**  
       - EQUAL (C = D): `[0, 0, -1, +1]`  
       - LOW (C < D): `[0, +1, -1, 0]`  

3. **Delegate Application**:  
   [reuse skill: valve-delta-application | when: delta vector selected | provides: simultaneous tank updates]  

**Verification**  
- Confirm the correct delta vector is selected based on the valve and comparison case.  
- Ensure the `valve-delta-application` skill is invoked for simultaneous updates.  

**Constraints / Guardrails**  
- Only supports comparison cases explicitly defined in rules (HIGH/EQUAL/LOW).  
- Assumes `valve-delta-application` handles delta application with clamping to zero.  
- No partial or delayed delta application.  

**Output**  
- Delta vector for the specified valve-comparison case, delegated to `valve-delta-application` for execution.
