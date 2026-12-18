

# Valve Delta Rules for Tank Level Prediction (TK09)

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) and its connected tanks.
2. **Compare the connected tanks** in the "before" state:
   - **HIGH** if left tank > right tank
   - **EQUAL** if both tanks are equal
   - **LOW** if left tank < right tank
3. **Apply the corresponding delta vector** from the rules below to all four tanks [A, B, C, D] simultaneously.
4. **Clamp all tank levels to ≥0** using `max(0, before[i] + delta[i])`.

---

## Conditional Rules (Supported Cases)
### **Valve V1 (A-B)**
- **LOW (A < B):** Delta = `[0, -1, -1, 0]`  
  *Example:* A remains, B decreases by 1, C decreases by 1, D unchanged.  
- **EQUAL (A = B):** Delta = `[0, 0, -1, 0]`  
  *Example:* C decreases by 1, others unchanged.  
- **HIGH (A > B):** Delta = `[0, -1, +1, +1]`  
  *Example:* B decreases by 1, C and D increase by 1.  

### **Valve V2 (B-C)**
- **LOW (B < C):** Delta = `[0, 0, 0, +1]`  
  *Example:* D increases by 1.  
- **EQUAL (B = C):** Delta = `[-1, 0, +1, 0]`  
  *Example:* A decreases by 1, C increases by 1.  
- **HIGH (B > C):** Delta = `[0, +1, -1, +1]`  
  *Example:* B increases by 1, C decreases by 1, D increases by 1.  

### **Valve V3 (C-D)**
- **LOW (C < D):** Delta = `[-1, 0, 0, +1]`  
  *Example:* A decreases by 1, D increases by 1.  
- **EQUAL (C = D):** Delta = `[-1, -1, +1, 0]`  
  *Example:* A and B decrease by 1, C increases by 1.  
- **HIGH (C > D):** Delta = `[0, 0, +1, 0]`  
  *Example:* C increases by 1.  

---

## Unresolved Cases
- **V1 (HIGH/LOW):** No consensus on delta vectors.  
  - **HIGH (A > B):** Conflicting rules (e.g., `[0,-1,+1,+1]` vs. `[0,0,+1,+1]`).  
  - **LOW (A < B):** Some sources suggest `[0,-1,-1,0]`, others `[0,-1,0,0]`.  
- **V2 (EQUAL/HIGH):**  
  - **EQUAL (B = C):** Conflicting deltas (e.g., `[-1,0,+1,0]` vs. `[0,0,0,0]`).  
  - **HIGH (B > C):** Rules vary (e.g., `[0,+1,-1,+1]` vs. `[0,0,-1,0]`).  
- **V3 (EQUAL/LOW):**  
  - **EQUAL (C = D):** Conflicting deltas (e.g., `[-1,-1,+1,0]` vs. `[0,0,0,0]`).  
  - **LOW (C < D):** Some sources suggest `[0,0,0,+1]` instead of `[-1,0,0,+1]`.  

---

## Key Notes
- **All deltas apply to all four tanks** simultaneously, even if the valve connects only two.  
- **Negative deltas** reduce tank levels, while **positive deltas** increase them.  
- **Zero deltas** leave levels unchanged.  
- **Clamping:** If a resulting level is below zero, set it to zero.  
- **Unresolved cases** require further experimentation.  

This skill synthesizes observed rules from multiple trajectories but acknowledges gaps in coverage for certain valve-comparison pairs.