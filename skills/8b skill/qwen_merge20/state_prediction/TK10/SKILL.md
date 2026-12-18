

# Valve Delta Rules for Tank Level Changes (TK10)

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) and its assigned tanks (A-B, B-C, C-D).
2. **Determine the comparison case** between the assigned tanks:
   - **HIGH** if left > right
   - **EQUAL** if left == right
   - **LOW** if left < right
3. **Retrieve the delta vector** from the rule table for the valve and comparison case.
4. **Apply the delta vector** to all four tanks simultaneously:
   - `next_state[i] = max(0, before[i] + delta[i])`
5. **Clamp all levels to zero** if negative.

## Supported Rules

### **Valve V1 (A-B)**
- **HIGH (A > B):** `[+1, 0, -1, +1]`  
  *Example:* A=5, B=4 → A=6, B=4, C=3, D=5  
- **EQUAL (A == B):** `[0, +1, 0, 0]`  
  *Example:* A=7, B=7 → B=8  
- **LOW (A < B):** `[0, -1, 0, +1]`  
  *Example:* A=7, B=8 → B=7, D=9  

### **Valve V2 (B-C)**
- **HIGH (B > C):** `[+1, -1, 0, -1]`  
  *Example:* B=9, C=5 → A=10, B=8, D=4  
- **EQUAL (B == C):** `[0, -1, 0, +1]`  
  *Example:* B=4, C=4 → B=3, D=5  
- **LOW (B < C):** `[0, 0, 0, +1]`  
  *Example:* B=6, C=8 → D=9  

### **Valve V3 (C-D)**
- **HIGH (C > D):** `[0, +1, -1, 0]`  
  *Example:* C=6, D=4 → B=5, C=5  
- **EQUAL (C == D):** `[+1, +1, 0, -1]`  
  *Example:* C=5, D=5 → A=6, B=6, D=4  
- **LOW (C < D):** `[0, 0, 0, -1]`  
  *Example:* C=5, D=6 → D=5  

---

## Unresolved Cases
- **V1 HIGH**: Conflicting evidence in H10 (step 4) suggests potential anomalies, but majority rules (H04, H08) support `[+1, 0, -1, +1]`.
- **V2 EQUAL/LOW**: No observed examples in H01, H03, H12.
- **V3 HIGH/EQUAL**: H01 and H02 conflict with H10/H14 on EQUAL case (e.g., H01: `[+1, +1, 0, -1]` vs. H10: `[+1, +1, 0, -1]` is consistent, but H02 has unresolved data).

---

## Applicability & Caveats
- **Simultaneous Updates**: All four tanks are updated with the delta vector, even if the valve connects only two tanks (e.g., V3 affects A and B in EQUAL case).
- **Clamping**: Levels below zero are set to zero.
- **Unresolved Cases**: Rules for V1 HIGH, V2 EQUAL/LOW, and V3 HIGH/EQUAL remain untested. Future tasks must validate these cases.

---

## Example Workflow
1. **Input**: `before = [5, 4, 6, 7]`, action = **V1**  
2. **Comparison**: A=5 > B=4 → **HIGH**  
3. **Delta**: `[+1, 0, -1, +1]`  
4. **Update**:  
   - A = 5 + 1 = 6  
   - B = 4 + 0 = 4  
   - C = 6 - 1 = 5  
   - D = 7 + 1 = 8  
5. **Result**: `[6, 4, 5, 8]`  

---

## Notes
- **Conflict Resolution**: Conflicting deltas (e.g., H10's V1 HIGH) are resolved by prioritizing majority evidence from multiple sources (H04, H08).
- **Edge Cases**: Tank levels reaching zero may suppress changes (e.g., V1 HIGH in H10's step 5).  
- **Unobserved Scenarios**: Rules for unresolved cases (e.g., V2 LOW) cannot be inferred from this trajectory.