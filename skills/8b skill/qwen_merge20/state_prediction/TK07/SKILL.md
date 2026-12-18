

# Valve Delta Rules for Tank Level Prediction (TK07)

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) and its connected tanks.
2. **Compare the levels of the connected tanks** to determine the comparison case:
   - **HIGH** if left > right
   - **EQUAL** if left == right
   - **LOW** if left < right
3. **Retrieve the delta vector** for the valve and comparison case from the rules below.
4. **Apply the delta vector** to all four tanks in [A, B, C, D] order:
   - `next_state[i] = max(0, before[i] + delta[i])`
5. **Clamp values** to zero if they drop below zero.

---

## Conditional Rules

### **Valve V1 (A-B)**
- **HIGH (A > B):** `[0, -1, +1, 0]`  
  *Supported by H01, H04, H17, H19*  
  *Example:* A=8, B=6 → B↓1, C↑1 (→ [8,5,9,10])
- **EQUAL (A = B):** `[+1, +1, 0, -1]`  
  *Supported by H01, H03*  
  *Example:* A=7, B=7 → A↑1, B↑1, D↓1 (→ [8,8,8,9])
- **LOW (A < B):** `[0, -1, 0, 0]`  
  *Supported by H02, H03, H04, H05*  
  *Example:* A=8, B=9 → B↓1 (→ [8,8,8,10])

### **Valve V2 (B-C)**
- **HIGH (B > C):** `[0, 0, -1, 0]`  
  *Supported by H02, H04, H05, H16*  
  *Example:* B=10, C=6 → C↓1 (→ [10,10,5,10])
- **LOW (B < C):** `[-1, +1, -1, 0]`  
  *Supported by H02, H03, H04, H05, H16*  
  *Example:* B=6, C=8 → A↓1, B↑1, C↓1 (→ [5,7,7,10])
- **EQUAL (B = C):** `[-1, 0, 0, +1]`  
  *Supported by H01, H06, H16*  
  *Example:* B=5, C=5 → A↓1, D↑1 (→ [4,5,5,8])

### **Valve V3 (C-D)**
- **HIGH (C > D):** `[+1, -1, +1, 0]`  
  *Supported by H04, H17, H19*  
  *Example:* C=8, D=3 → A↑1, B↓1, C↑1 (→ [11,4,9,3])
- **LOW (C < D):** `[0, -1, 0, 0]`  
  *Supported by H01, H02, H03, H05*  
  *Example:* C=7, D=8 → B↓1 (→ [8,7,7,8])
- **EQUAL (C = D):** `[0, +1, +1, 0]`  
  *Supported by H03, H08, H10*  
  *Example:* C=8, D=8 → B↑1, C↑1 (→ [8,9,9,8])

---

## Unresolved Cases
1. **V1 EQUAL (A = B):** Conflicting deltas observed (e.g., `[1,1,0,-1]` vs `[1,1,0,0]`).  
2. **V2 EQUAL (B = C):** No evidence in trajectories.  
3. **V3 EQUAL (C = D) or HIGH (C > D):** Conflicting deltas in H03 and H05.  
4. **V1 LOW (A < B):** Delta may vary (e.g., `[0,-1,0,0]` vs `[0,-1,-1,0]`).  
5. **V2 HIGH (B > C):** Conflicting deltas in H05 and H10.  
6. **V3 LOW (C < D):** Conflicting deltas in H03 and H15.

---

## Key Observations
- **Delta vectors apply to all four tanks** simultaneously, even if the valve connects only two.  
- **Clamping to zero** is enforced if any tank’s level drops below zero.  
- **Comparison cases** are strictly based on the connected tanks (e.g., V3 checks C vs D).  
- **Unresolved cases** must be treated as unknown unless further evidence is provided.  

---

## Notes
- This skill synthesizes rules from multiple trajectories but acknowledges unresolved conflicts.  
- Apply deltas strictly as per the rules; unresolved cases should not be assumed.  
- Trajectories with reward=0 (e.g., H12, H14) do not invalidate supported rules.