

# Valve Delta Rules for Tank Level Adjustments (Instance: TK11)

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) and its connected tanks (A-B for V1, B-C for V2, C-D for V3).
2. **Determine the comparison case** between the connected tanks:
   - **HIGH** if the left tank > right tank.
   - **EQUAL** if the left tank == right tank.
   - **LOW** if the left tank < right tank.
3. **Retrieve the delta vector** for the valve and comparison case from the rule table.
4. **Apply the delta vector** to all four tanks [A, B, C, D] simultaneously.
5. **Clamp all tank levels** to zero if negative.

## Conditional Rules
### **Valve V1 (A-B)**
- **HIGH (A > B):** `[0, +1, 0, 0]`  
  *Example:* A remains, B increases by 1.  
- **EQUAL (A == B):** `[-1, +1, 0, 0]`  
  *Example:* A decreases by 1, B increases by 1.  
- **LOW (A < B):** `[+1, -1, 0, +1]`  
  *Example:* A increases by 1, B decreases by 1, D increases by 1.  
  *Note:* D's change is unexplained but consistent with this rule.

### **Valve V2 (B-C)**
- **HIGH (B > C):** `[0, 0, 0, -1]`  
  *Example:* D decreases by 1.  
- **EQUAL (B == C):** `[+1, -1, 0, +1]`  
  *Example:* A increases by 1, B decreases by 1, D increases by 1.  
- **LOW (B < C):** `[0, -1, 0, +1]`  
  *Example:* B decreases by 1, D increases by 1.  
  *Note:* B and C remain unchanged, D is affected.

### **Valve V3 (C-D)**
- **HIGH (C > D):** `[0, -1, -1, 0]`  
  *Example:* B and C decrease by 1.  
- **EQUAL (C == D):** `[0, -1, +1, -1]`  
  *Example:* B decreases by 1, C increases by 1, D decreases by 1.  
- **LOW (C < D):** `[0, +1, 0, 0]`  
  *Example:* B increases by 1.  

## Unresolved Cases
- **V2 EQUAL (B == C):** Conflicting evidence exists (e.g., H02 and H04 suggest [1, -1, 0, +1] vs. [0, -1, 0, +1]). Further data is required.
- **V3 HIGH (C > D):** Confirmed in H01, H02, H04, H05, H15, but H03 contradicts it (Step 3). Clamping to zero may resolve discrepancies.
- **V1 EQUAL (A == B):** Confirmed in H01, H04, H05, H20.  
- **V1 LOW (A < B):** Confirmed in H03, H04, H05, H20.  
- **V2 LOW (B < C):** Confirmed in H02, H04, H05, H12, H14, H16.  
- **V3 LOW (C < D):** Confirmed in H02, H04, H05, H12, H14, H16.  

## Key Observations
- **Delta vectors apply to all four tanks** simultaneously, even if the valve connects only two tanks.  
- **Negative levels are clamped to zero** (e.g., if a tank’s level drops below zero after applying Δ).  
- **Trajectory H01** confirms the validity of these rules for the given conditions.  
- **Untested scenarios** (e.g., V2 HIGH, V3 EQUAL) may behave differently but are not confirmed here.  

## Example
**Before:** [A=8, B=9, C=4, D=9]  
**Action:** V1 (A-B)  
**Comparison:** LOW (A < B)  
**Delta:** [1, -1, 0, +1]  
**After:** [A=9, B=8, C=4, D=10]  

This skill is specific to the observed cases in the trajectory. Generalization to untested scenarios requires further data.