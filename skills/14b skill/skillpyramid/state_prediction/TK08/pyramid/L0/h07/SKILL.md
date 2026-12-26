---
name: state-prediction-tk08-h07
description: |
  Skill: Valve Action Rules from Trajectory H07
---

### Skill: Valve Action Rules from Trajectory H07

**Observed Rules:**
1. **V2 (B vs C)**  
   - **HIGH (B > C):** Delta = `[-1, +1, -1, 0]`  
     *Example:* Step 1: `[2,8,5,9]` → `[1,9,4,9]`.  
     *Clamped A to 0 in Step 5: `[0,8,2,12]` → `[0,9,1,12]` (A: -1 clamped to 0).*

2. **V3 (C vs D)**  
   - **LOW (C < D):** Delta = `[-1, 0, -1, +1]`  
     *Examples:*  
     - Step 2: `[1,9,4,9]` → `[0,9,3,10]` (A: -1 clamped to 0).  
     - Step 3: `[0,9,3,10]` → `[0,9,2,11]` (A: -1 clamped to 0).  

3. **V1 (A vs B)**  
   - **LOW (A < B):** Delta = `[0, -1, 0, +1]`  
     *Example:* Step 6: `[0,9,1,12]` → `[0,8,1,13]`.  
     *Conflict:* Step 4: `[0,9,2,12]` → `[0,8,2,12]` (D: +1 expected but unchanged).  

**Unresolved Cases:**  
- **V1 (LOW):** Inconsistent D change in Step 4 (delta for D: 0 vs +1).  
- **V2 (HIGH):** Step 5's A change (-1 clamped) aligns with the rule, but Step 1's A change (-1) was unclamped.  

**Applicability:**  
- Rules for V2 and V3 are consistent across steps.  
- V1's rule is supported by Step 6 but contradicted in Step 4.  

**Trajectory Evidence:**  
- **H07:** Confirms V2 (HIGH) and V3 (LOW) rules.  
- **Unconfirmed:** V1's rule in Step 4 (D unchanged despite +1 delta).  

**Conclusion:**  
Apply deltas for V2 (HIGH) and V3 (LOW) as observed. For V1 (LOW), use `[0, -1, 0, +1]` but note Step 4’s discrepancy.
