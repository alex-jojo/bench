---
name: state-prediction-tk02-h12
description: |
  Skill: Valve Rule Inference from Trajectory Observations
---

### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
1. **Valve V1:**
   - **HIGH (A > B):** Applies delta `[-1, 0, -1, +1]` to [A, B, C, D].  
     *Example:* Initial [5,3,6,7] → [4,3,5,8] (A↓1, B→, C↓1, D↑1).  
   - **LOW (A < B):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: delta for V1 LOW]  

2. **Valve V2:**
   - **EQUAL (B = C):** Applies delta `[0, 0, +1, -1]`.  
     *Example:* Initial [2,3,3,8] → [2,3,4,7] (B→, C↑1, D↓1).  
   - **LOW (B < C):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: delta for V2 LOW]  

3. **Valve V3:**
   - **LOW (C < D):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: delta for V3 LOW]  
   - **HIGH (C > D) or EQUAL (C = D):** No evidence in the trajectory.  

**Unresolved Cases:**  
- **V1 EQUAL (A = B):** No evidence in the trajectory.  
- **V2 HIGH (B > C):** No evidence.  
- **V3 HIGH (C > D) or EQUAL (C = D):** No evidence.  

**Observations:**  
- The rules are derived from the trajectory's steps, where each valve's delta is determined by the comparison of its connected tanks.  
- Changes to non-connected tanks (e.g., C and D during V1 activation) follow fixed patterns tied to the comparison case, not the valve's direct connections.  
- The trajectory's reward of 0 indicates the agent failed to reach the goal within the budget, but this does not invalidate the inferred rules.  

**Limitations:**  
- Rules for untested cases (e.g., V1 EQUAL) remain speculative.  
- The delta for non-connected tanks (e.g., C and D during V1 activation) may depend on external factors not captured in the provided data.  

**Citation:**  
Trajectory `H12` provides evidence for V1-HIGH, V1-LOW, V2-EQUAL, and V3-LOW. Other cases are untested.
