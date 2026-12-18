---
name: state-prediction-tk11-h05
description: |
  Skill: Valve Behavior Rules from Trajectory H05 with Reused Delta Rules
---

### Skill: Valve Behavior Rules from Trajectory H05

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **EQUAL (A = B):** [reuse skill: valve-delta-rules | when: V1 EQUAL | provides: [-1, +1, 0, 0]]  
     *Example:* [8,8,3,7] → [7,9,3,7] (A↓1, B↑1).
   - **HIGH (A > B):** [reuse skill: valve-delta-rules | when: V1 HIGH | provides: [0, +1, 0, 0]]  
     *Example:* [7,9,3,6] → [7,10,3,6] (B↑1).

2. **Valve V2 (B-C):**
   - **HIGH (B > C):** [reuse skill: valve-delta-rules | when: V2 HIGH | provides: [0, 0, 0, -1]]  
     *Example:* [7,9,3,7] → [7,9,3,6] (D↓1).

3. **Valve V3 (C-D):**
   - **LOW (C < D):** [reuse skill: valve-delta-rules | when: V3 LOW | provides: [0, +1, 0, 0]]  
     *Example:* [8,8,3,7] → [8,9,3,7] (B↑1).

**Unresolved Cases:**  
- **V1 with LOW (A < B):** No data provided.  
- **V2 with EQUAL (B = C):** No data provided.  
- **V3 with HIGH (C > D):** No data provided.  

**Key Observations:**  
- Valve actions affect **all four tanks** simultaneously, not just the connected ones.  
- The delta vector depends on the **comparison case** and the valve, not just the connected tanks.  
- The trajectory achieves the goal (reward=1) by applying these rules without exhausting the budget.  

**Workflow:**  
1. Identify the valve (V1, V2, V3) and comparison case (HIGH, LOW, EQUAL) from the current state.  
2. For resolved cases, retrieve the delta vector from [reuse skill: valve-delta-rules]. For unresolved cases, use local rules.  
3. Apply the delta to all four tanks (A, B, C, D) simultaneously.  
4. Clamp any tank level below zero to zero.  

**Verification:**  
- Confirm the delta vector matches the valve and comparison case using the shared rules.  
- Ensure all four tanks are updated with the delta, even if unrelated to the valve.  

**Constraints:**  
- Only the specified valve is active; others remain unchanged.  
- Deltas are fixed per valve/comparison case as defined in the shared skill.  
- Clamping to zero is enforced for negative values.  
- Unresolved cases must be handled locally as they are not covered by the shared rules.
