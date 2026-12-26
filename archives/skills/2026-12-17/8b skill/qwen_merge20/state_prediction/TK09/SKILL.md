

# Valve Delta Rules for Tank Level Prediction (TK09)

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) based on the action.
2. **Compare the connected tanks** to determine the comparison case:
   - **HIGH**: Left tank > Right tank
   - **EQUAL**: Left tank = Right tank
   - **LOW**: Left tank < Right tank
3. **Retrieve the delta vector** for the valve and comparison case from the supported rules.
4. **Apply the delta vector** to all four tanks simultaneously:
   - `next_state[i] = max(0, before[i] + delta[i])`
5. **Handle unresolved cases** by noting uncertainty in the rules.

---

## Conditional Rules

### **Valve V1 (A and B)**
- **EQUAL (A = B)**: Delta = `[0, 0, -1, 0]`  
  *Example: A=3, B=3 → C decreases by 1.*
- **HIGH (A > B)**: Delta = `[0, -1, +1, +1]`  
  *Example: A=8, B=5 → B decreases by 1, C/D increase by 1.*
- **LOW (A < B)**: **Unresolved** (conflicting deltas: `[0,-1,0,0]` vs `[0,-1,-1,0]`)

### **Valve V2 (B and C)**
- **EQUAL (B = C)**: Delta = `[-1, 0, +1, 0]`  
  *Example: B=7, C=7 → A decreases by 1, C increases by 1.*
- **LOW (B < C)**: Delta = `[0, 0, 0, +1]`  
  *Example: B=3, C=8 → D increases by 1.*
- **HIGH (B > C)**: Delta = `[0, +1, -1, +1]`  
  *Example: B=9, C=4 → B increases by 1, C decreases by 1, D increases by 1.*

### **Valve V3 (C and D)**
- **EQUAL (C = D)**: Delta = `[-1, -1, +1, 0]`  
  *Example: C=7, D=7 → A/B decrease by 1, C increases by 1.*
- **LOW (C < D)**: Delta = `[-1, 0, 0, +1]`  
  *Example: C=5, D=6 → A decreases by 1, D increases by 1.*
- **HIGH (C > D)**: Delta = `[0, 0, +1, 0]`  
  *Example: C=9, D=6 → C increases by 1.*

---

## Unresolved Cases
- **V1 (LOW)**: Conflicting deltas (`[0,-1,0,0]` vs `[0,-1,-1,0]`).
- **V2 (EQUAL/HIGH)**: No data for EQUAL or HIGH cases.
- **V3 (EQUAL/HIGH)**: No data for EQUAL or HIGH cases.

---

## Notes
- **All deltas apply to all four tanks** simultaneously, even if the valve connects only two.
- **Negative values** clamp to zero (e.g., `max(0, before[i] + delta[i])`).
- **Unresolved cases** may have different deltas not observed in the provided trajectories.