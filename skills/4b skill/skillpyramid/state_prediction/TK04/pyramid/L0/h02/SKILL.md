---
name: state-prediction-tk04-h02
description: |
  **Skill Output:**
---

**Skill Output:**  
The supported rules for valve operations are derived from the trajectory "H02" and the observed before/after states.  

**Rules for V1 (A/B):**  
- **LOW (A < B):** Delta `[0, +1, 0, 0]` (e.g., step 1: A=5, B=6 → B increases by 1).  
- **EQUAL (A = B):** Delta `[-1, 0, +1, 0]` (e.g., step 3: A=6, B=6 → A decreases by 1, C increases by 1).  

**Rules for V2 (B/C):**  
- **HIGH (B > C):** Delta `[+1, -1, +1, 0]` (e.g., step 2: B=7, C=2 → B decreases by 1, C increases by 1).  
- **EQUAL (B = C):** Delta `[0, +1, +1, 0]` (e.g., step 6: B=5, C=5 → B and C increase by 1).  

**Rules for V3 (C/D):**  
- **HIGH (C > D):** Delta `[0, 0, 0, 0]` (e.g., step 4: C=4, D=3 → no change).  

**Unresolved Cases:**  
- V1 **HIGH (A > B)**: No observed data.  
- V2 **LOW (B < C)**: No observed data.  
- V3 **EQUAL (C = D)** or **LOW (C < D)**: No observed data.  

**Evidence:**  
- Trajectory "H02" confirms rules for V1 (LOW, EQUAL), V2 (HIGH, EQUAL), and V3 (HIGH).  
- No rules are universally applicable beyond the observed cases.  

**Conclusion:**  
The trajectory provides partial validation for specific valve-comparison cases but leaves other scenarios untested. Future steps require additional data to resolve unresolved rules.
