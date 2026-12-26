

# Valve Delta Rules for Tank Level Adjustments (TK03)

## Supported Rules
### **Valve V1 (A & B)**
- **HIGH (A > B):** Δ = `[+1, 0, 0, 0]`  
  *Example:* A increases by 1, others unchanged.  
- **LOW (A < B):** Δ = `[0, +1, 0, -1]`  
  *Example:* B increases by 1, D decreases by 1.  
- **EQUAL (A = B):** Δ = `[1, -1, -1, 0]`  
  *Example:* A increases by 1, B and C decrease by 1.  

### **Valve V2 (B & C)**
- **LOW (B < C):** Δ = `[-1, -1, +1, 0]`  
  *Example:* B and C decrease/increase by 1.  
- **HIGH (B > C):** Δ = `[0, 0, 0, +1]`  
  *Example:* D increases by 1.  
- **EQUAL (B = C):** Δ = `[-1, 0, -1, 0]`  
  *Example:* B and C decrease by 1.  

### **Valve V3 (C & D)**
- **EQUAL (C = D):** Δ = `[-1, 0, -1, 0]`  
  *Example:* C decreases by 1, others unchanged.  
- **LOW (C < D):** Δ = `[-1, +1, +1, 0]`  
  *Example:* C increases by 1, B increases by 1.  
- **HIGH (C > D):** Δ = `[0, 0, -1, 0]`  
  *Example:* C decreases by 1.  

---

## Unresolved Cases
- **V1 in EQUAL (A = B)**: Conflicting deltas observed (e.g., `[1, -1, -1, 0]` vs. `[0, 0, 0, 0]`).  
- **V1 in LOW (A < B)**: Conflicting deltas observed (e.g., `[0, +1, 0, -1]` vs. `[0, +1, 0, 0]`).  
- **V2 in LOW (B < C)**: Only one example exists (H02), but rules for other cases (EQUAL, HIGH) are untested.  
- **V2 in HIGH (B > C)**: Conflicting deltas observed (e.g., `[0, 0, 0, +1]` vs. `[0, 0, +1, 0]`).  
- **V3 in HIGH (C > D)**: No observed examples.  
- **V3 in LOW (C < D)**: Conflicting deltas observed (e.g., `[-1, +1, +1, 0]` vs. `[-1, +1, +1, 0]` in most sources).  

---

## Application Procedure
1. **Identify the specified valve (V1, V2, or V3).**  
2. **Compare the assigned tanks (A & B for V1, B & C for V2, C & D for V3) to determine the comparison case:**  
   - **HIGH**: Left tank > Right tank  
   - **EQUAL**: Left tank = Right tank  
   - **LOW**: Left tank < Right tank  
3. **Look up the delta vector for the valve and comparison case** (see "Supported Rules").  
4. **Apply the delta vector to all four tanks simultaneously:**  
   - `next_state[i] = max(0, before[i] + delta[i])`  
   - Clamp negative values to 0.  
5. **Repeat for each valve opening in the sequence.**  

---

## Key Notes
- **Delta vectors apply to all four tanks** (even if the valve connects only two).  
- **Conflicting rules** for unresolved cases cannot be inferred from the data.  
- **Clamping to zero** ensures tank levels remain nonnegative.  

This skill synthesizes observed patterns from multiple trajectories but acknowledges gaps in coverage for certain comparison cases.