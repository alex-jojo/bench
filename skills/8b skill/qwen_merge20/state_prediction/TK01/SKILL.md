

# Valve Delta Rules for Tank Level Adjustments

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) and its connected tanks (A-B for V1, B-C for V2, C-D for V3).
2. **Determine the comparison case** using the `before` state of the connected tanks:
   - **HIGH**: Left tank > Right tank (e.g., A > B for V1).
   - **EQUAL**: Left tank == Right tank.
   - **LOW**: Left tank < Right tank.
3. **Apply the delta vector** for the valve and comparison case (see below).
4. **Update all four tanks** simultaneously using `next_state[i] = max(0, before[i] + delta[i])`.

## Supported Rules
### **Valve V1 (A & B)**
- **HIGH (A > B):** Δ = `[+1, 0, 0, 0]`  
  *Example:* A increases by 1, others unchanged.  
- **EQUAL (A == B):** Δ = `[0, +1, 0, 0]`  
  *Example:* B increases by 1.  
- **LOW (A < B):** **Unresolved** (no observed data).  

### **Valve V2 (B & C)**
- **HIGH (B > C):** Δ = `[0, +1, -1, 0]`  
  *Example:* B increases by 1, C decreases by 1.  
- **EQUAL (B == C):** Δ = `[0, 0, +1, 0]`  
  *Example:* C increases by 1.  
- **LOW (B < C):** Δ = `[0, -1, +1, 0]`  
  *Example:* B decreases by 1, C increases by 1.  

### **Valve V3 (C & D)**
- **HIGH (C > D):** Δ = `[0, 0, +1, 0]`  
  *Example:* C increases by 1.  
- **EQUAL (C == D):** Δ = `[0, 0, 0, 0]`  
  *Example:* No change.  
- **LOW (C < D):** Δ = `[0, 0, -1, +1]`  
  *Example:* C decreases by 1, D increases by 1.  

## Unresolved Cases
- **V1 LOW (A < B):** No observed data.  
- **V2 HIGH (B > C):** No observed data.  
- **V3 EQUAL (C == D):** No observed data.  

## Notes
- **Delta vectors apply to all four tanks** simultaneously, even if the valve only affects two.  
- **Clamping:** If a resulting level is below zero, set it to zero.  
- **Inconsistencies:** Some sources suggest non-connected tanks may be affected (e.g., V3 LOW affecting A), but this is unconfirmed. Use the rules above unless further evidence is provided.  

## Example
**Before:** `[8, 5, 10, 9]`  
**Action:** V1 (A > B)  
**Delta:** `[+1, 0, 0, 0]`  
**Next State:** `[9, 5, 10, 9]`  

This skill synthesizes observed rules from multiple trajectories, prioritizing consistent patterns while noting unresolved cases.