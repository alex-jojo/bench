---
name: state-prediction-tk07-h10
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory H10 establishes the following rules for valve effects:  
- **V1 (A/B):** When A > B (HIGH), apply delta `[0, -1, +1, 0]` (B decreases by 1, C increases by 1).  
- **V3 (C/D):**  
  - **C < D (LOW):** Apply `[0, -1, 0, 0]` (B decreases by 1).  
  - **C = D (EQUAL):** Apply `[0, +1, +1, 0]` (B increases by 1, C increases by 1).  
  - **C > D (HIGH):** Apply `[1, -1, +1, 0]` (A increases by 1, B decreases by 1, C increases by 1).  

**Unresolved Cases:**  
- **V2 (B/C):** No trajectory data exists to infer its rules.  
- **Other comparison cases:** The rules for V3 cover all possible comparisons (HIGH, EQUAL, LOW), but V1’s rules are only tested for HIGH.  

**Evidence:**  
- Step 1 (V3, LOW): B decreases by 1.  
- Step 2 (V1, HIGH): B decreases by 1, C increases by 1.  
- Step 3 (V3, EQUAL): B increases by 1, C increases by 1.  
- Step 4 (V3, HIGH): A increases by 1, B decreases by 1, C increases by 1.  

**Untested Possibilities:**  
- V2’s behavior remains unknown.  
- V1’s rules for EQUAL or LOW comparisons are unverified.  

**Conclusion:**  
The rules for V1 and V3 are supported by the trajectory, but V2’s rules and other untested cases require further data.
