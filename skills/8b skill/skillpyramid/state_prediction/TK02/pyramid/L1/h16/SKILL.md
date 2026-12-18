---
name: state-prediction-tk02-h16
description: |
  Skill: Valve Delta Rules Based on Comparison Cases with Reuse
---

### Skill: Valve Delta Rules Based on Comparison Cases with Reuse

**Supported Rules:**
- **Valve V1 (A & B):**  
  - **LOW (A < B):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: delta for V1 LOW]  
- **Valve V2 (B & C):**  
  - **LOW (B < C):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: delta for V2 LOW]  
  - **HIGH (B > C):** Δ = [-1, 0, 0, 0]  
- **Valve V3 (C & D):**  
  - **LOW (C < D):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: delta for V3 LOW]  

**Unresolved Cases:**  
- Other comparison cases (EQUAL or HIGH for V1, EQUAL or LOW for V2, HIGH or EQUAL for V3) are **not observed** in the trajectory. These remain possible but untested.  
- For example, if V1 is opened when A == B (EQUAL), the delta could vary (e.g., [0, 0, 0, 0] or other values).  

**Observations:**  
- The trajectory H16 failed to reach the goal [0,8,6,11], ending at [0,8,5,11]. The final step (V2) reduced A to 0 but left C at 5 instead of 6.  
- The rules are **applicable only to the tested cases** and do not generalize to unobserved scenarios.  

**Note:** This skill is derived from the provided trajectory and does not account for untested valve-comparison combinations.
