---
name: state-prediction-tk03-h20
description: |
  Skill: Valve Effect Rules with Reuse of Deterministic Core for Water Level Adjustments
---

### Skill: Valve Effect Rules with Reuse of Deterministic Core for Water Level Adjustments

#### **Supported Rules**
1. **Valve V1 (A and B):**  
   - **Comparison HIGH (A > B):** A increases by 1, B unchanged.  
   - **Comparison LOW (A < B):** B increases by 1.  

2. **Valve V2 (B and C):**  
   - **Comparison LOW (B < C):** B decreases by 1, C increases by 1.  
   - **Comparison HIGH (B > C):** C increases by 1.  

3. **Valve V3 (C and D):**  
   - **Comparison EQUAL (C = D):** C decreases by 1, D unchanged.  
   - **Comparison LOW (C < D):** C increases by 1, D unchanged.  

#### **Unresolved Cases**
- **Step 5 (Valve V3, C=4 < D=5):** The rule predicts C should increase by 1 (to 5), but the after state shows C=4. This discrepancy may indicate an error in the data or an untested scenario where the valve's effect is zero, though this contradicts the problem's stated rules.

#### **Applicability**
- These rules apply when the valve is opened exactly once, and the comparison is determined by the tanks it affects. All changes occur simultaneously, and levels are clamped to zero if negative.

#### **Citations**
- **Trajectory H20:** Steps 1–7 provide evidence for the rules, with step 5 highlighting an unresolved inconsistency.

[reuse skill: valve-comparison-adjustment | when: valve comparison is known (HIGH/EQUAL/LOW) | provides: deterministic tank level adjustments]
