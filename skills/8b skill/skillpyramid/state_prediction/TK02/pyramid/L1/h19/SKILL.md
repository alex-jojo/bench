---
name: state-prediction-tk02-h19
description: |
  Skill: Valve Rule Inference from Trajectory H19 with reuse of standard LOW delta vectors
---

### Skill: Valve Rule Inference from Trajectory H19

**Supported Rules:**
1. **Valve V1:**
   - **EQUAL (A = B):**  
     Change vector: `[+1, 0, 0, -1]`  
     *Example:* Step 1 (A=6, B=6 → A=7, D=4).  
   - **LOW (A < B):**  
     [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: [1,0,0,0] delta]  

2. **Valve V2:**
   - **LOW (B < C):**  
     [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: [-1,+1,0,+1] delta]  
     *Example:* Step 2 (B=6, C=9 → A=6, B=7, D=5).  

3. **Valve V3:**
   - **LOW (C < D):**  
     [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: [-1,0,-1,0] delta]  
     *Example:* Steps 3–4 (C=9, D=5 → C=10, C=11).  

**Unresolved Cases:**  
- **V1 with HIGH (A > B):** No data to determine the vector.  
- **V2 with HIGH (B > C) or EQUAL (B = C):** No data to determine the vector.  
- **V3 with EQUAL (C = D) or LOW (C < D):** No data to determine the vector.  

**Key Observations:**  
- The change vector for a valve depends on the comparison case between its connected tanks.  
- Non-connected tanks may experience unintended changes (e.g., D in Step 1), suggesting the rules apply to all four tanks, not just the connected ones.  
- The trajectory fails to reach the goal, but individual steps follow the inferred rules.  

This skill is limited to the observed cases and cannot generalize to untested scenarios.
