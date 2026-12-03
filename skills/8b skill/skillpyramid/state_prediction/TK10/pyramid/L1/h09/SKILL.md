---
name: state-prediction-tk10-h09
description: |
  Skill: Valve Behavior Based on Comparison with Reused Adjustment Logic
---

### Skill: Valve Behavior Based on Comparison

**Rules for Each Valve:**

1. **Valve V1 (A and B):**
   - **HIGH (A > B):**  
     [reuse skill: tank-comparison-adjustment | when: V1 HIGH | provides: A+1, C-1, D+1]  
   - **LOW (A < B):**  
     [reuse skill: tank-comparison-adjustment | when: V1 LOW | provides: B-1]  
   - **EQUAL (A = B):**  
     [reuse skill: tank-comparison-adjustment | when: V1 EQUAL | provides: No change]  

2. **Valve V2 (B and C):**
   - **HIGH (B > C):**  
     [reuse skill: tank-comparison-adjustment | when: V2 HIGH | provides: B-1, D-1]  
   - **LOW (B < C):**  
     [reuse skill: tank-comparison-adjustment | when: V2 LOW | provides: C-1]  
   - **EQUAL (B = C):**  
     [reuse skill: tank-comparison-adjustment | when: V2 EQUAL | provides: No change]  

3. **Valve V3 (C and D):**
   - **LOW (C < D):**  
     [reuse skill: tank-comparison-adjustment | when: V3 LOW | provides: D-1]  
   - **HIGH (C > D):**  
     [reuse skill: tank-comparison-adjustment | when: V3 HIGH | provides: C-1]  
   - **EQUAL (C = D):**  
     [reuse skill: tank-comparison-adjustment | when: V3 EQUAL | provides: No change]  

**Evidence from Trajectory H09:**  
- All observed changes align with the above rules, confirming their validity for the tested cases.  
- The final goal state [9,2,0,8] is achieved through sequential valve openings, validating the rules' applicability.  

**Note:** This skill delegates all adjustment logic to the `tank-comparison-adjustment` skill, ensuring standardized comparison and adjustment rules for all valve types. Untested scenarios may require further experimentation.
