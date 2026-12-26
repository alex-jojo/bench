---
name: state-prediction-tk03-h12
description: |
  Skill: Valve Behavior Rules Based on Tank Comparisons with Reuse
---

### Skill: Valve Behavior Rules Based on Tank Comparisons with Reuse

#### **Rules for Each Valve**  
1. **V1 (A and B):**  
   - **HIGH (A > B):** [reuse skill: valve-comparison-adjustment | when: V1 HIGH | provides: A+1/B+0]  
   - **EQUAL (A == B):** [reuse skill: valve-comparison-adjustment | when: V1 EQUAL | provides: A+1/B-1]  
   - **LOW (A < B):** [reuse skill: valve-comparison-adjustment | when: V1 LOW | provides: A+1/B-1]  

2. **V2 (B and C):**  
   - **HIGH (B > C):** Unresolved (no observed pattern).  
   - **EQUAL (B == C):** [reuse skill: valve-comparison-adjustment | when: V2 EQUAL | provides: B-1/C-1]  
   - **LOW (B < C):** [reuse skill: valve-comparison-adjustment | when: V2 LOW | provides: B-1/C+1]  

3. **V3 (C and D):**  
   - **HIGH (C > D):** Unresolved (no observed pattern).  
   - **EQUAL (C == D):** [reuse skill: valve-comparison-adjustment | when: V3 EQUAL | provides: C-1/D+0]  
   - **LOW (C < D):** [reuse skill: valve-comparison-adjustment | when: V3 LOW | provides: C+1/D-1]  

---

#### **Observations from Trajectory H12**  
- **V1** behavior is consistent with the rules derived from the first two steps (EQUAL → A+1/B-1; HIGH → A+1/B+0).  
- **V2** behavior matches the LOW case (B < C → B-1/C+1) in the final step.  
- **V3** behavior aligns with EQUAL cases (C == D → C-1/D+0) in steps 3 and 4.  

---

#### **Unresolved Cases**  
- **V1 HIGH, EQUAL, and LOW scenarios:** The rule assumes consistent changes (A+1/B-1 for EQUAL and LOW, A+1/B+0 for HIGH), but no additional data confirms this.  
- **V2 HIGH scenario:** The rule (B+1/C-1) is untested.  
- **V3 HIGH and LOW scenarios:** The rule (C-1/D+1 for HIGH, C+1/D-1 for LOW) lacks validation.  

---

#### **Applicability**  
These rules apply to the observed comparisons in the trajectory. They are **not universally guaranteed** but are supported by the provided evidence. Alternative explanations (e.g., different delta values) remain possible for untested cases.
