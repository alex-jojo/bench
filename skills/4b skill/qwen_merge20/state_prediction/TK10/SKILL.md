

# Valve Delta Rules for Instance TK10

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) based on the action.
2. **Determine the comparison case** for the valve's assigned tanks:
   - **HIGH**: Left tank > Right tank
   - **EQUAL**: Left tank = Right tank
   - **LOW**: Left tank < Right tank
3. **Retrieve the delta vector** for the valve and comparison case:
   - Use the rules below, noting conflicts and unresolved cases.
4. **Apply the delta vector** to all four tanks simultaneously:
   - `next_state[i] = max(0, before[i] + delta[i])`

---

## Conditional Rules

### **V1 (A/B)**
- **LOW (A < B)**: Δ = `[0, -1, 0, +1]`  
  (Confirmed in H01, H03, H05, H07, H12, H15)  
- **EQUAL (A = B)**: Δ = `[0, +1, 0, 0]`  
  (Confirmed in H01, H03, H05, H12, H15)  
- **HIGH (A > B)**: Δ = `[1, 0, -1, +1]`  
  (Confirmed in H04, H08, H13, H15)  
  - **Conflict**: H13 step 6 shows Δ = `[1, 0, 0, +1]` (unresolved).  

---

### **V2 (B/C)**
- **HIGH (B > C)**: Δ = `[0, -1, 0, -1]`  
  (Confirmed in H04, H05, H06, H12, H15)  
- **EQUAL (B = C)**: Δ = `[0, -1, 0, +1]`  
  (Confirmed in H01, H08, H12, H15)  
- **LOW (B < C)**: Δ = `[0, 0, 0, +1]`  
  (Confirmed in H03, H07, H08, H12, H15)  
  - **Conflict**: H02 step 6 shows Δ = `[0, -1, 0, 0]` (unresolved).  

---

### **V3 (C/D)**
- **EQUAL (C = D)**: Δ = `[1, 1, 0, -1]`  
  (Confirmed in H01, H04, H10, H12, H15)  
  - **Conflict**: H02 step 4 shows Δ = `[0, 0, 0, 0]` (unresolved).  
- **HIGH (C > D)**: Δ = `[0, 0, -1, 0]`  
  (Confirmed in H04, H09, H10, H15)  
- **LOW (C < D)**: Δ = `[0, 0, 0, -1]`  
  (Confirmed in H03, H05, H06, H08, H09, H10, H12, H15)  
  - **Conflict**: H09 step 3 shows Δ = `[0, 0, 0, -2]` (unresolved).  

---

## Unresolved Cases
- **V1 HIGH**: Conflicting deltas in H13 step 6 (Δ = `[1, 0, 0, +1]` vs. `[1, 0, -1, +1]`).  
- **V2 EQUAL**: Conflicting deltas in H02 step 6 (Δ = `[0, -1, 0, 0]` vs. `[0, -1, 0, +1]`).  
- **V3 EQUAL**: Conflicting deltas in H02 step 4 (Δ = `[0, 0, 0, 0]` vs. `[1, 1, 0, -1]`).  
- **V3 LOW**: Conflicting deltas in H09 step 3 (Δ = `[0, 0, 0, -2]` vs. `[0, 0, 0, -1]`).  

---

## Notes
- **Fixed Deltas**: Each valve has a fixed delta per comparison case, as per the problem statement.  
- **Unverified Cases**: Rules for untested comparison cases (e.g., V1 EQUAL, V2 LOW, V3 HIGH) are uncertain due to lack of evidence.  
- **Clamping**: All tank levels are clamped to zero if negative after applying deltas.  

This skill synthesizes consistent rules from multiple sources while highlighting conflicts and unresolved cases. For new tasks, apply the rules for the specified valve and comparison case, and note any discrepancies as evidence.