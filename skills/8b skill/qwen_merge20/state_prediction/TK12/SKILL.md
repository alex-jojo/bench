

# Valve Delta Rules for Comparison Cases (TK12)

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) and its assigned tanks.
2. **Determine the comparison case** based on the initial `[A, B, C, D]` levels:
   - **HIGH**: Left tank > Right tank (e.g., A > B for V1)
   - **EQUAL**: Left tank = Right tank
   - **LOW**: Left tank < Right tank
3. **Select the delta vector** for the valve and comparison case from the supported rules.
4. **Apply the delta** to all four tanks simultaneously:  
   `next_state[i] = max(0, before[i] + delta[i])`  
5. **Clamp values to zero** if negative.

---

## Supported Rules

### **Valve V1 (A & B)**
- **LOW (A < B)**:  
  Δ = **[-1, 0, 0, 0]**  
  *Example:* A=5 → 4, B=7 → 7 (from H01, H05, H07)
- **EQUAL (A = B)**:  
  Δ = **[-1, 0, 0, 0]**  
  *Example:* A=4 → 3, B=4 → 4 (from H05, H07)
- **HIGH (A > B)**:  
  Δ = **[-1, 0, +1, -1]**  
  *Example:* A=8 → 7, B=7 → 7, C=5 → 6, D=4 → 3 (from H08, H16)

---

### **Valve V2 (B & C)**
- **HIGH (B > C)**:  
  Δ = **[1, -1, 0, -1]**  
  *Example:* B=9 → 8, C=6 → 6, A=7 → 8, D=5 → 4 (from H02, H07, H12)
- **LOW (B < C)**:  
  Δ = **[0, 0, +1, -1]**  
  *Example:* B=6 → 6, C=7 → 8, D=9 → 8 (from H02, H04, H09, H15)
- **EQUAL (B = C)**:  
  Δ = **[0, 0, 0, 0]**  
  *Example:* B=6 → 6, C=6 → 6 (from H01, H04, H07)

---

### **Valve V3 (C & D)**
- **EQUAL (C = D)**:  
  Δ = **[0, 0, +1, 0]**  
  *Example:* C=5 → 6, D=5 → 5 (from H01, H02, H05, H07)
- **HIGH (C > D)**:  
  Δ = **[0, +1, -1, 0]**  
  *Example:* C=8 → 7, D=4 → 4, B=7 → 8 (from H01, H04, H07, H10)
- **LOW (C < D)**:  
  Δ = **[0, 0, 0, 0]** (untested) or **[1, 1, -1, 0]** (from H02, H06, H09)  
  *Note:* Conflicting deltas exist; unresolved.

---

## Unresolved Cases
1. **V1's HIGH case**:  
   - Conflicting deltas (e.g., H08: [-1, 0, +1, -1] vs. H04: [0, 0, 0, 0]).  
   - Assume **[-1, 0, +1, -1]** unless evidence contradicts.
2. **V2's EQUAL case**:  
   - No observed examples. Default to **[0, 0, 0, 0]**.
3. **V3's LOW case**:  
   - Conflicting deltas (e.g., H02: [1, 1, -1, 0] vs. H01: [0, 0, 0, 0]).  
   - Assume **[0, 0, 0, 0]** unless evidence contradicts.
4. **V3's HIGH case affecting B**:  
   - Observed in H01, H04, H07, H10 (e.g., B increases by 1).  
   - This is **part of the rule** (even though B is not directly connected to V3).

---

## Caveats
- **Clamping to zero**: Apply `max(0, before[i] + delta[i])` for all tanks.
- **Ambiguity in deltas**: Use the most supported rules (e.g., V3's HIGH case uses [0, +1, -1, 0]).
- **Unobserved cases**: Default to **[0, 0, 0, 0]** unless evidence contradicts.

---

## Example
**Before**: [5, 7, 5, 9]  
**Action**: V1 (A < B → LOW)  
**Delta**: [-1, 0, 0, 0]  
**After**: [4, 7, 5, 9]  

**Before**: [7, 9, 6, 6]  
**Action**: V2 (B > C → HIGH)  
**Delta**: [1, -1, 0, -1]  
**After**: [8, 8, 6, 5]  

**Before**: [8, 8, 6, 4]  
**Action**: V3 (C > D → HIGH)  
**Delta**: [0, +1, -1, 0]  
**After**: [8, 9, 5, 4]  

---

## Notes
- **Rules apply only to observed cases**. Unlisted scenarios (e.g., V1's EQUAL) are not validated.  
- **Trajectory anomalies**: Step 3 in H05 (V1 HIGH with delta [0, 0, 0, 0]) is likely a typo; use [-1, 0, +1, -1] as per H08.  
- **Indirect effects**: V3's HIGH case may affect B (as observed in H01, H07).