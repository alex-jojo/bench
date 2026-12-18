---
name: state-prediction-tk02-h08
description: |
  Skill: Valve Delta Rules for Comparison Cases with Reused Delta Vectors
---

### Skill: Valve Delta Rules for Comparison Cases  

**Supported Rules:**  
1. **Valve V1 (A & B):**  
   - **LOW (A < B):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: [ +1, 0, 0, 0 ]]  
     *Example:* Step 4 (A=6, B=8 → A+1, B=8).  

2. **Valve V2 (B & C):**  
   - **LOW (B < C):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: [ -1, +1, 0, +1 ]]  
     *Example:* Step 1 (B=6, C=10 → B+1, C=10, A-1, D+1).  
   - **HIGH (B > C):** Untested (no data).  
   - **EQUAL (B = C):** Untested (no data).  

3. **Valve V3 (C & D):**  
   - **HIGH (C > D):** Delta = [ 0, 0, +1, 0 ]  
     *Example:* Step 2 (C=10, D=8 → C+1, D=8).  
   - **LOW (C < D):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: [ -1, 0, -1, 0 ]]  
     *Example:* Step 3 (C=8, D=10 → C-1, D=10, A-1, B=0).  
   - **EQUAL (C = D):** Untested (no data).  

**Observations:**  
- The trajectory H08 successfully reaches the goal by applying the known deltas for LOW and HIGH cases.  
- **Unresolved Cases:** Rules for EQUAL comparisons and HIGH/LOW cases for other valves (e.g., V2's HIGH, V3's LOW) remain untested.  
- **Critical Dependency:** The delta vector for each valve is applied to **all four tanks** simultaneously, regardless of the valve's direct connection.  

**Caveats:**  
- This skill is limited to the cases explicitly covered in the trajectory. Other scenarios may require additional data.  
- The delta for V2 in LOW case increases D by +1, which is counterintuitive but consistent with the observed results.  

**Trajectory ID Reference:** H08 (steps 1, 2, 4, 5, 6, 7).
