---
name: state-prediction-tk06-h02
description: |
  Skill: Valve Effect Rules Based on Comparison
---

### Skill: Valve Effect Rules Based on Comparison

#### **Supported Rules**
1. **V1 (A and B):**
   - **LOW (A < B):** A decreases by 1, B remains unchanged.  
     *Example:* Initial [3,4,7,7] → [2,4,7,7] (A=3 < B=4 → A-1).
   - **EQUAL (A == B):** B decreases by 1, A remains unchanged.  
     *Example:* Initial [4,4,6,6] → [4,3,5,6] (A=4 == B=4 → B-1).
   - **HIGH (A > B):** **Unobserved** (no data in trajectory).

2. **V2 (B and C):**
   - **LOW (B < C):** C decreases by 1, B remains unchanged.  
     *Example:* Initial [2,4,7,7] → [3,4,6,6] (B=4 < C=7 → C-1).
   - **EQUAL (B == C):** **Unobserved** (no data in trajectory).
   - **HIGH (B > C):** **Unobserved** (no data in trajectory).

3. **V3 (C and D):**
   - **EQUAL (C == D):** C and D remain unchanged.  
     *Example:* Initial [2,4,7,7] → [3,4,7,7] (C=7 == D=7 → no change).  
     *Example:* Initial [3,4,6,6] → [4,4,6,6] (C=6 == D=6 → no change).
   - **LOW (C < D) or HIGH (C > D):** **Unobserved** (no data in trajectory).

#### **Unresolved Cases**
- **V1's HIGH (A > B):** No observed examples to infer the effect.  
- **V2's EQUAL or HIGH (B == C or B > C):** No observed examples.  
- **V3's LOW or HIGH (C < D or C > D):** No observed examples.  

#### **Observations**
- The trajectory confirms that **V1 and V2** have consistent effects for **LOW** comparisons.  
- **V3** only shows behavior for **EQUAL** comparisons.  
- The **inconsistency in step 2** (A increasing when V3 is opened) suggests either an error in the trajectory or unaccounted rules (e.g., indirect effects on other tanks).  

#### **Applicability**
- These rules apply only to the observed cases. Untested scenarios (e.g., V1's HIGH) require further data.  
- The final step (V1 opening when A == B) confirms the **EQUAL** rule for V1, aligning with the goal state.  

#### **Citations**
- **Trajectory H02** (steps 1, 3, 6 for V1; step 4 for V2; steps 2, 5 for V3).  
- **Goal achievement** in H02 validates the inferred rules for V1's EQUAL case.  

This skill is limited to the observed patterns and cannot generalize to untested scenarios.
