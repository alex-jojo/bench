

# Valve Delta Rules for Tank Level Adjustments (TK11)

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) and its connected tanks (A-B for V1, B-C for V2, C-D for V3).
2. **Compare the levels** of the connected tanks:
   - **HIGH** if left > right (e.g., A > B for V1).
   - **EQUAL** if left == right.
   - **LOW** if left < right.
3. **Retrieve the delta vector** for the valve and comparison case from the rules below.
4. **Apply the delta** to all four tanks simultaneously:  
   `next_state[i] = max(0, before[i] + delta[i])`.
5. **Clamp negative values** to zero (e.g., if a tank's level drops below zero).

---

## Conditional Rules

### **Valve V1 (A-B)**
- **HIGH (A > B):** `[0, +1, 0, 0]`  
  *Example:* A remains, B increases by 1.  
- **LOW (A < B):** `[+1, -1, 0, +1]`  
  *Example:* A increases by 1, B decreases by 1, D increases by 1.  
- **EQUAL (A == B):** `[-1, +1, 0, 0]`  
  *Example:* A decreases by 1, B increases by 1.  

### **Valve V2 (B-C)**
- **HIGH (B > C):** `[0, 0, 0, -1]`  
  *Example:* D decreases by 1.  
- **LOW (B < C):** `[0, -1, 0, +1]`  
  *Example:* B decreases by 1, D increases by 1.  
- **EQUAL (B == C):** `[+1, -1, 0, +1]`  
  *Example:* A increases by 1, B decreases by 1, D increases by 1.  

### **Valve V3 (C-D)**
- **HIGH (C > D):** `[0, -1, -1, 0]`  
  *Example:* B and C decrease by 1.  
- **LOW (C < D):** `[0, +1, 0, 0]`  
  *Example:* B increases by 1.  
- **EQUAL (C == D):** `[0, -1, +1, -1]`  
  *Example:* B decreases by 1, C increases by 1, D decreases by 1.  

---

## Unresolved Cases
- **Valve V2's HIGH case** (B > C): Confirmed in multiple sources (e.g., H01, H14) but may have edge cases (e.g., D=0).  
- **Valve V3's HIGH case** (C > D): Confirmed in H01, H09, H13, but may interact with B in untested scenarios.  
- **Valve V1's LOW case** (A < B): Confirmed in H03, H04, H05, but may affect D in edge cases.  
- **Valve V2's EQUAL case** (B == C): Confirmed in H02, H14, but may have exceptions if B or C is 0.  
- **Valve V3's EQUAL case** (C == D): Confirmed in H09, H13, but may require clamping if D is 0.  

---

## Key Observations
- **Delta vectors apply to all four tanks** (A, B, C, D) regardless of valve connections.  
- **Negative levels are clamped to zero** (e.g., if a tank's level drops below zero after applying Δ).  
- **Rules are derived from trajectory H01–H20** and apply to the observed cases. Untested scenarios (e.g., V2 HIGH with D=0) may behave differently.  

---

## Notes
- This skill is specific to the provided instance (TK11) and assumes consistent rules within the same context.  
- **Unresolved cases** require further evidence to confirm or refute.  
- **Delta vectors are fixed** per valve and comparison case, but interactions with non-connected tanks (e.g., V2 affecting D) are documented.  

--- 

This skill synthesizes the most consistent rules from all sources while explicitly noting unresolved cases and edge conditions.