---
name: state-prediction-tk03-h05
description: |
  Skill: Valve Effect Rules for [A, B, C, D] Tanks with shared comparison logic
---

### Skill: Valve Effect Rules for [A, B, C, D] Tanks with shared comparison logic

**Rules Extracted from Trajectory H05:**

1. **Valve V1 (A-B):**  
   - **HIGH (A > B):** A increases by 1, B remains unchanged.  
   - **EQUAL (A = B):** Unobserved in this trajectory.  
   - **LOW (A < B):** B increases by 1, A remains unchanged.  

2. **Valve V2 (B-C):**  
   - **LOW (B < C):** B decreases by 1, C increases by 1.  
   - **EQUAL (B = C):** Unobserved in this trajectory.  
   - **HIGH (B > C):** B increases by 1, C decreases by 1.  

3. **Valve V3 (C-D):**  
   - **HIGH (C > D):** C decreases by 1, D remains unchanged.  
   - **EQUAL (C = D):** Unobserved in this trajectory.  
   - **LOW (C < D):** D decreases by 1, C increases by 1.  

**Applicability and Unresolved Cases:**  
- The observed rules apply to the specific comparisons in the trajectory (e.g., V1's HIGH case).  
- **EQUAL comparisons** for all valves are not tested in this instance, so their effects remain unconfirmed.  
- **LOW comparisons** for V1 and V3 are not explicitly tested, but their rules are inferred from the observed patterns.  
- **Untested possibilities** include scenarios where tanks are equal or other comparison outcomes.  

**Evidence-Based Constraints:**  
- The trajectory confirms that opening V1 when A > B increases A by 1 (H05 Step 1).  
- Opening V2 when B < C decreases B and increases C (H05 Step 2).  
- Opening V3 when C > D decreases C by 1 (H05 Step 3 and 4).  
- These rules are consistent with the observed after-states and budget constraints (no overflow).  

**Note:** This skill is limited to the observed cases in H05. Other scenarios (e.g., EQUAL comparisons) require additional testing.

[reuse skill: valve-comparison-adjustment | when: valve comparison is resolved | provides: deterministic tank adjustments]
