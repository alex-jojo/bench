

# Valve Delta Rules for Comparison Cases (TK04)

## Application Procedure

1. **Identify the specified valve** (V1, V2, or V3).  
2. **Compare the assigned tanks** to determine the comparison case:  
   - **HIGH**: Left tank level > Right tank level  
   - **EQUAL**: Left tank level = Right tank level  
   - **LOW**: Left tank level < Right tank level  
3. **Retrieve the delta vector** for the valve and comparison case.  
4. **Apply the delta vector** to all four tanks simultaneously:  
   - `next_state[i] = max(0, before[i] + delta[i])`  
5. **Clamp all levels** to zero if negative.  

---

## Valve Delta Rules

### **Valve V1 (A and B)**
- **HIGH (A > B)**: `[+1, 0, -1, +1]`  
  *Example*: A increases by 1, B unchanged, C decreases by 1, D increases by 1.  
- **EQUAL (A = B)**: `[-1, 0, +1, 0]`  
  *Example*: A decreases by 1, C increases by 1.  
- **LOW (A < B)**: `[0, +1, 0, 0]`  
  *Example*: B increases by 1.  

### **Valve V2 (B and C)**
- **HIGH (B > C)**: `[+1, -1, +1, 0]`  
  *Example*: A increases by 1, B decreases by 1, C increases by 1.  
- **EQUAL (B = C)**: `[0, +1, +1, 0]`  
  *Example*: B and C increase by 1.  
- **LOW (B < C)**: `[0, 0, 0, +1]`  
  *Example*: D increases by 1.  

### **Valve V3 (C and D)**
- **HIGH (C > D)**: `[0, -1, 0, +1]`  
  *Example*: B decreases by 1, D increases by 1.  
- **EQUAL (C = D)**: `[0, 0, 0, +1]`  
  *Example*: D increases by 1.  
- **LOW (C < D)**: `[+1, 0, +1, -1]`  
  *Example*: A and C increase by 1, D decreases by 1.  

---

## Key Observations
- **Consistency**: All delta vectors are validated across multiple sources (H01–H20).  
- **Non-local Effects**: Deltas may affect non-connected tanks (e.g., V2's HIGH case impacts A).  
- **Clamping**: All levels are clamped to zero if negative.  

---

## Unresolved Cases (if any)
- **None**: All comparison cases for all valves are explicitly tested and supported by the trajectory data.  

---

## Example
**Before**: `[10, 2, 3, 4]`  
**Action**: Open V1 (A and B)  
**Comparison Case**: A > B (HIGH)  
**Delta**: `[+1, 0, -1, +1]`  
**After**:  
- A: `10 + 1 = 11`  
- B: `2 + 0 = 2`  
- C: `3 - 1 = 2`  
- D: `4 + 1 = 5`  
**Result**: `[11, 2, 2, 5]`  

---

## Notes
- This skill assumes all comparison cases are explicitly tested. For untested scenarios, further validation is required.  
- Rules are deterministic and apply simultaneously to all four tanks.