

# Valve Delta Rules and Application Procedure for Instance TK08

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) and its connected tanks.  
   - V1 connects **A & B**  
   - V2 connects **B & C**  
   - V3 connects **C & D**  

2. **Determine the comparison case** based on the **before** state:  
   - **HIGH** if left tank > right tank  
   - **EQUAL** if left tank = right tank  
   - **LOW** if left tank < right tank  

3. **Retrieve the delta vector** for the valve and comparison case from the rule table below.  

4. **Apply the delta vector** to all four tanks simultaneously:  
   - `next_state[i] = max(0, before[i] + delta[i])`  

5. **Clamp all tank levels** to ≥0.  

---

## Conditional Rules

### **Valve V1 (A & B)**
- **LOW (A < B):**  
  Δ = `[0, -1, 0, +1]`  
  *Example:* A=3, B=4 → B decreases by 1, D increases by 1.  

- **EQUAL (A = B):**  
  Δ = `[+1, -1, -1, 0]`  
  *Example:* A=3, B=3 → A increases by 1, B and C decrease by 1.  

- **HIGH (A > B):**  
  Δ = `[0, +1, 0, 0]`  
  *Example:* A=4, B=2 → B increases by 1.  

---

### **Valve V2 (B & C)**
- **HIGH (B > C):**  
  Δ = `[-1, +1, -1, 0]`  
  *Example:* B=3, C=2 → A and C decrease by 1, B increases by 1.  

- **LOW (B < C):**  
  Δ = `[0, -1, 0, 0]`  
  *Example:* B=3, C=6 → B decreases by 1.  

- **EQUAL (B = C):**  
  Δ = `[-1, -1, 0, 0]`  
  *Example:* B=6, C=6 → A and B decrease by 1.  

---

### **Valve V3 (C & D)**
- **LOW (C < D):**  
  Δ = `[-1, 0, -1, +1]`  
  *Example:* C=3, D=6 → A and C decrease by 1, D increases by 1.  

- **HIGH (C > D):**  
  Δ = `[-1, 0, 0, -1]`  
  *Example:* C=6, D=3 → A and D decrease by 1.  

- **EQUAL (C = D):**  
  Δ = `[+1, 0, 0, 0]`  
  *Example:* C=3, D=3 → A increases by 1.  

---

## Unresolved Cases
1. **V2's HIGH case** has conflicting deltas:  
   - Some sources (H01, H04, H05) use `[-1, +1, -1, 0]`.  
   - Others (H07, H14) suggest `[0, +1, -1, 0]`.  
   *Resolution:* Prioritize the majority rule `[-1, +1, -1, 0]` based on consistency across H01, H04, H05, and H15.  

2. **V3's HIGH case** has conflicting deltas:  
   - Some sources (H07, H10, H14) use `[-1, 0, 0, -1]`.  
   - Others (H18) suggest `[0, 0, +1, -1]`.  
   *Resolution:* Use `[-1, 0, 0, -1]` as the default.  

3. **V2's EQUAL case** is consistently `[-1, -1, 0, 0]` (H02, H03, H06, H07, H10, H12, H13, H16).  

4. **V3's EQUAL case** is consistently `[+1, 0, 0, 0]` (H06, H12, H13).  

---

## Key Notes
- **All deltas apply to all four tanks** simultaneously, even those not directly connected to the valve.  
- **Clamping to zero** ensures no tank level drops below zero.  
- **Unresolved cases** (e.g., V2's LOW, V3's LOW) are not supported by sufficient evidence.  

This skill provides deterministic rules for observed cases and highlights unresolved scenarios requiring further validation.