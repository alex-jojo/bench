---
name: state-prediction-tk05-h12
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory **H12**, the rules for valve actions are:  

1. **V1 (A/B):**  
   - **Comparison_case = EQUAL or LOW (A ≤ B):** Delta = `[-1, 0, 0, 0]`.  
   - **Unresolved:** No evidence for HIGH (A > B).  

2. **V2 (B/C):**  
   - **Comparison_case = HIGH (B > C):** Delta = `[0, 0, +1, 0]`.  
   - **Unresolved:** No evidence for EQUAL or LOW.  

3. **V3 (C/D):**  
   - **Comparison_case = LOW (C < D):** Delta = `[0, 0, +1, +1]`.  
   - **Unresolved:** No evidence for EQUAL or HIGH.  

**Supported Rules:**  
- V1’s delta is fixed at `[-1, 0, 0, 0]` for EQUAL or LOW (A/B).  
- V2’s delta is `[0, 0, +1, 0]` for HIGH (B/C).  
- V3’s delta is `[0, 0, +1, +1]` for LOW (C/D).  

**Unverified Cases:**  
- V1’s HIGH (A > B) and other comparison cases for V2/V3 remain untested.  
- No evidence to confirm or refute rules for these scenarios.  

**Trajectory Evidence:**  
- Steps 1, 3, 5 (V1) and 2 (V2), 4 (V3) confirm the above rules.  
- All updates apply simultaneously, with max(0, before[i] + delta[i]).  

**Conclusion:**  
The rules are derived from observed cases in **H12**, but untested scenarios (e.g., V1 HIGH, V2 EQUAL/LOW, V3 EQUAL/HIGH) require further data.
