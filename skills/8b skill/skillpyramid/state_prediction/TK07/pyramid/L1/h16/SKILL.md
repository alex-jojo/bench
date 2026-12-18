---
name: state-prediction-tk07-h16
description: |
  Determines valve-comparison cases and selects delta vectors for delta application via reuse
---

### Skill: Valve Action Delta Rules with Delta Application Reuse

**Purpose**  
Identify valve-comparison cases (HIGH/EQUAL/LOW) and select appropriate delta vectors for tank updates, delegating the actual delta application to the `valve-delta-application` skill.

**When to Use**  
- When analyzing valve actions based on tank level comparisons.  
- When selecting delta vectors for tank updates based on valve-comparison cases.  
- When the task requires determining rules for specific valve-comparison scenarios.  

**Inputs / Expected Context**  
- Current water levels of tanks A, B, C, D in [A, B, C, D] order.  
- Specified valve (V1, V2, or V3) to open.  
- Predefined delta vectors for each valve-comparison case (HIGH/EQUAL/LOW).  

**Workflow**  
1. **Determine Comparison Case**:  
   - For the specified valve, compare the levels of its connected tanks:  
     - V1 (A-B): Compare A and B.  
     - V2 (B-C): Compare B and C.  
     - V3 (C-D): Compare C and D.  
   - Classify as HIGH (left > right), EQUAL (left == right), or LOW (left < right).  

2. **Select Delta Vector**:  
   - Retrieve the predefined delta vector for the valve and comparison case:  
     - **Valve V1 (A and B):**  
       - **LOW (A < B):** `[0, -1, 0, 0]` (B decreases by 1).  
     - **Valve V2 (B and C):**  
       - **HIGH (B > C):** `[0, 0, -1, 0]` (C decreases by 1).  
       - **EQUAL (B == C):** `[-1, 0, 0, +1]` (A decreases by 1, D increases by 1).  

3. **Delegate Delta Application**:  
   ```text
   [reuse skill: valve-delta-application | when: delta vector selected | provides: simultaneous tank updates]
   ```  
   - Pass the selected delta vector and current tank levels to `valve-delta-application` for simultaneous updates.  

**Verification**  
- Confirm the comparison case is correctly identified based on tank levels.  
- Validate the selected delta vector matches the valve-comparison rules.  
- Ensure the delta application is delegated to `valve-delta-application` for execution.  

**Constraints / Guardrails**  
- Only supports tested comparison cases with predefined delta vectors.  
- Untested cases (e.g., V1-HIGH, V2-LOW) cannot be inferred.  
- Requires `valve-delta-application` to handle simultaneous delta application.  

**Output**  
- Updated water levels of tanks A, B, C, D in [A, B, C, D] order after delta application via `valve-delta-application`.
