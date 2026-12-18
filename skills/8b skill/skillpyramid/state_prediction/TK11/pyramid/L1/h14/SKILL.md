---
name: state-prediction-tk11-h14
description: |
  Infers valve rules from trajectory observations using shared delta rules
---

### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A & B):**  
  - **HIGH (A > B):** [reuse skill: valve-delta-rules | when: V1 HIGH | provides: delta vector]  
  - **LOW (A < B):** [reuse skill: valve-delta-rules | when: V1 LOW | provides: delta vector]  
  - **EQUAL (A == B):** [reuse skill: valve-delta-rules | when: V1 EQUAL | provides: delta vector]  

- **V2 (B & C):**  
  - **HIGH (B > C):** [reuse skill: valve-delta-rules | when: V2 HIGH | provides: delta vector]  
  - **LOW (B < C):** [reuse skill: valve-delta-rules | when: V2 LOW | provides: delta vector]  
  - **EQUAL (B == C):** [reuse skill: valve-delta-rules | when: V2 EQUAL | provides: delta vector]  

- **V3 (C & D):**  
  - **HIGH (C > D):** [reuse skill: valve-delta-rules | when: V3 HIGH | provides: delta vector]  
  - **LOW (C < D):** [reuse skill: valve-delta-rules | when: V3 LOW | provides: delta vector]  
  - **EQUAL (C == D):** [reuse skill: valve-delta-rules | when: V3 EQUAL | provides: delta vector]  

**Unresolved Cases:**  
- **V1:** No data for EQUAL or LOW comparisons.  
- **V2:** No data for EQUAL comparisons beyond the first step.  
- **V3:** No observations in this trajectory.  

**Key Observations:**  
- Valve actions affect **all four tanks** simultaneously, not just connected ones.  
- Delta vectors depend on the **comparison case** (HIGH/EQUAL/LOW) between connected tanks.  
- The **budget** (7 steps) was exhausted, but individual steps (e.g., V2's EQUAL case) were valid.  

**Evidence Rules Out:**  
- V2’s EQUAL case cannot have Δ = [0, -1, 0, +1] (as seen in step 1).  
- V1’s HIGH case is confirmed, but other cases remain untested.  

**Workflow:**
1. Identify the valve (V1, V2, V3) and comparison case (HIGH, LOW, EQUAL) from the current state.
2. Retrieve the corresponding delta vector from [reuse skill: valve-delta-rules].
3. Apply the delta to all four tanks (A, B, C, D) simultaneously.
4. Clamp any tank level below zero to zero.

**Verification:**
- Confirm the delta vector matches the valve and comparison case via the shared rules.
- Ensure all four tanks are updated with the delta, even if unrelated to the valve.

**Constraints:**
- Only the specified valve is active; others remain unchanged.
- Deltas are sourced from the shared skill and cannot be modified.
- Clamping to zero is enforced for negative values.
