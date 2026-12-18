---
name: state-prediction-tk05-h08
description: |
  Skill: Valve Delta Rules for Comparison Cases with Reuse
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**  
- **V1 (A & B):**  
  - **EQUAL (A = B):** Δ = [-1, 0, 0, 0]  
    *Observed in steps 1 and 3 (trajectories H08).*
- **V2 (B & C):**  
  - **LOW (B < C):** Δ = [0, 0, +1, 0]  
    *Observed in steps 4 and 5 (trajectories H08).*
- **V3 (C & D):**  
  - **HIGH (C > D):** Δ = [0, 0, 0, -1]  
    *Observed in steps 2, 6, and 7 (trajectories H08).*

**Unresolved Cases:**  
- Other comparison cases (e.g., V1 HIGH/LOW, V2 EQUAL/HIGH, V3 EQUAL/LOW) are not tested in this trajectory. Their deltas remain unspecified and could vary based on unobserved rules.  
- The rules are applicable only to the observed cases; no guarantees for other scenarios.  

**Key Observations:**  
- The delta vector is applied to all four tanks simultaneously, with non-zero values only for the valve’s assigned tanks.  
- Negative results are clamped to zero (e.g., D = 1 → 0 in step 7).  
- The trajectory successfully reaches the goal, confirming the validity of the inferred rules for the tested cases.  

**Limitations:**  
- This skill does not rule out alternative rules for untested comparison cases.  
- The rules are specific to the given trajectory and may not generalize to other instances.  

[reuse skill: valve-delta-rule-comparison-cases | when: valve action and comparison case | provides: standardized delta vectors]
