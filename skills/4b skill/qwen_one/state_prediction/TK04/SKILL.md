

**Skill: Valve Delta Rules for Comparison Cases**

**Rules for V1 (A, B):**
- **HIGH (A > B):** Delta `[+1, 0, 0, 0]`  
  *Applies when A > B. Example: H03, H07.*
- **EQUAL (A = B):** Delta `[-1, 0, 0, 0]`  
  *Applies when A = B. Example: H05.*
- **LOW (A < B):** Delta `[0, +1, 0, 0]`  
  *Applies when A < B. Example: H02.*

**Rules for V2 (B, C):**
- **HIGH (B > C):** Delta `[-1, +1, +1, 0]`  
  *Applies when B > C. Example: H02.*
- **EQUAL (B = C):** Delta `[0, +1, +1, 0]`  
  *Applies when B = C. Example: H02.*
- **LOW (B < C):** Delta `[0, 0, +1, 0]`  
  *Applies when B < C. Example: H05.*

**Rules for V3 (C, D):**
- **EQUAL (C = D):** Delta `[0, 0, 0, +1]`  
  *Applies when C = D. Example: H01, H05, H06.*
- **HIGH (C > D):** Delta `[0, 0, 0, +1]`  
  *Applies when C > D. Example: H02, H07.*
- **LOW (C < D):** Delta `[0, 0, +1, -1]`  
  *Applies when C < D. Example: H15.*  
  **Note:** H03 (C=2, D=9) shows conflicting results (delta `[0, 0, 0, 0]`), suggesting potential exceptions or data inconsistencies.

**Unresolved Cases:**
- **V3 in LOW (C < D):** H03 (C=2, D=9) shows delta `[0, 0, 0, 0]`, conflicting with the rule `[0, 0, +1, -1]`. This may indicate an error in the data or an exception not covered by the rules. Further validation is needed.

**Trajectory Evidence:**
- **H01:** V3 (EQUAL) → `[0, 0, 0, +1]`  
- **H02:** V2 (HIGH) → `[-1, +1, +1, 0]`, V3 (HIGH) → `[0, 0, 0, +1]`  
- **H05:** V1 (EQUAL) → `[-1, 0, 0, 0]`, V2 (LOW) → `[0, 0, +1, 0]`  
- **H15:** V3 (LOW) → `[0, 0, +1, -1]` (conflict with H03).  

**Conclusion:** The rules are consistent across most trajectories, but exceptions (e.g., H03) suggest possible data anomalies. Use the rules for general cases, and verify with additional evidence if conflicts arise.