---
name: state-prediction-tk10-h11
description: |
  Skill: Valve Delta Rules with Delta Vector Reuse
---

### Skill: Valve Delta Rules with Delta Vector Reuse

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **LOW (A < B):** Delta = [0, -1, 0, +1]  
     *Example:* Initial [3,8,3,3] → [3,7,3,4] (A remains, B decreases, D increases).

2. **Valve V2 (B-C):**
   - **HIGH (B > C):** Delta = [1, -1, 0, -1]  
     *Example:* Initial [3,7,3,3] → [4,6,3,2] (A increases, B decreases, D decreases).

3. **Valve V3 (C-D):**
   - **EQUAL (C = D):** Delta = [0, 0, 0, 0]  
     *Example:* Initial [3,7,3,3] → [3,7,3,3] (no change).  
   - **HIGH (C > D):** Delta = [0, +1, -1, 0]  
     *Example:* Initial [4,6,3,2] → [4,7,2,2] (B increases, C decreases).

**Unresolved Cases:**
- **Valve V1:**  
  - **HIGH (A > B)** and **EQUAL (A = B)**: No data provided to infer deltas.  
- **Valve V2:**  
  - **LOW (B < C)** and **EQUAL (B = C)**: No data provided.  
- **Valve V3:**  
  - **LOW (C < D)**: No data provided.  

**Observations:**
- The trajectory H11 demonstrates that opening valves can alter tank levels based on comparison cases, but not all cases are covered.  
- The reward of 0 indicates the goal [5,10,1,1] was not achieved, possibly due to budget or incorrect valve sequences.  

**Note:** This skill delegates delta application to [reuse skill: delta-vector-application | when: valve-comparison-known | provides: parallel delta application]. Unresolved scenarios require further data.

## Workflow
1. Identify the specified valve (V1, V2, V3) and comparison case (HIGH/EQUAL/LOW) from the before state.
2. Retrieve the delta vector for the valve-comparison pair using the rules above.
3. [reuse skill: delta-vector-application | when: valve-comparison-known | provides: parallel delta application]
4. Record the resulting state and transition evidence (goal achievement or budget exhaustion).

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair.
- Unresolved cases must be explicitly noted.
- Delegates delta application to delta-vector-application for consistency and reusability.
