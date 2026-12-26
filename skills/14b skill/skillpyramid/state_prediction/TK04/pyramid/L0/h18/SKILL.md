---
name: state-prediction-tk04-h18
description: |
  Skill: Valve Action Rules from Trajectory H18
---

### Skill: Valve Action Rules from Trajectory H18

**Observed Rules:**
1. **V1 (A-B comparison):**
   - **HIGH (A > B):** `[+1, 0, -1, +1]`  
     *Evidence:* Step 3 (before: [11,7,7,6] → after: [12,7,6,7]).

2. **V2 (B-C comparison):**
   - **EQUAL (B = C):** `[0, +1, +1, 0]`  
     *Evidence:* Step 2 (before: [11,6,6,6] → after: [11,7,7,6]).
   - **HIGH (B > C):** `[+1, -1, +1, 0]`  
     *Evidence:* Step 4 (before: [12,7,6,7] → after: [13,6,7,7]).

3. **V3 (C-D comparison):**
   - **LOW (C < D):** `[+1, 0, +1, -1]`  
     *Evidence:* Step 1 (before: [10,6,5,7] → after: [11,6,6,6]) and Step 6 (before: [13,6,7,8] → after: [14,6,8,7]).
   - **EQUAL (C = D):** `[0, 0, 0, +1]`  
     *Evidence:* Step 5 (before: [13,6,7,7] → after: [13,6,7,8]).

**Unresolved Cases:**
- **V1 (A-B):** No evidence for LOW (A < B) or EQUAL (A = B).
- **V2 (B-C):** No evidence for LOW (B < C).
- **V3 (C-D):** No evidence for HIGH (C > D).

**Conclusion:**  
The observed rules apply to the tested comparison cases in trajectory H18. Untested cases (e.g., V1's LOW/EQUAL, V2's LOW, V3's HIGH) remain possible but cannot be confirmed by this data.
