---
name: state-prediction-tk03-h17
description: |
  Skill: Valve Effect Rules from Trajectory H17 with Delta Vector Reuse
---

### Skill: Valve Effect Rules from Trajectory H17

**Supported Rules:**
1. **Valve V1 (A-B connection):**
   - **Comparison LOW (A < B):** [reuse skill: valve-delta-vector-application | when: V1 LOW | provides: [0,+1,0,-1]]  
     *Example:* Step 1 (A=2, B=5 → LOW) → B increases by 1, D decreases by 1.
   - **Comparison HIGH (A > B):** [reuse skill: valve-delta-vector-application | when: V1 HIGH | provides: [0,0,0,0]]  
     *Example:* Default no change for unobserved HIGH case.
   - **Comparison EQUAL (A = B):** [reuse skill: valve-delta-vector-application | when: V1 EQUAL | provides: [0,0,0,0]]  
     *Example:* Default no change for unobserved EQUAL case.

2. **Valve V2 (B-C connection):**
   - **Comparison HIGH (B > C):** [reuse skill: valve-delta-vector-application | when: V2 HIGH | provides: [0,0,0,+1]]  
     *Example:* Step 2 (B=6, C=3 → HIGH) → D increases by 1.
   - **Comparison LOW (B < C):** [reuse skill: valve-delta-vector-application | when: V2 LOW | provides: [-1,-1,+1,0]]  
     *Example:* Default no change for unobserved LOW case.
   - **Comparison EQUAL (B = C):** [reuse skill: valve-delta-vector-application | when: V2 EQUAL | provides: [0,0,0,0]]  
     *Example:* Default no change for unobserved EQUAL case.

3. **Valve V3 (C-D connection):** No data provided in this trajectory.

**Unresolved Cases:**
- V1's behavior when **A > B** or **A = B**.
- V2's behavior when **B < C** or **B = C**.
- V3's behavior for all comparison cases.

**Observations:**
- The trajectory H17 shows that opening V1 and V2 alters non-connected tanks (e.g., V1 affects D, V2 affects D). This suggests that the valve's change vector applies to all four tanks, not just the connected ones.  
- The reward of 0 indicates the goal `[1,8,4,8]` was not achieved, but the steps provide evidence for specific valve rules.  
- No evidence rules out other possibilities (e.g., V1 might have different deltas for HIGH or EQUAL comparisons).  

**Applicability:**  
These rules apply only to the observed cases in trajectory H17. Other scenarios (e.g., V1 with HIGH, V2 with LOW) require further data.
