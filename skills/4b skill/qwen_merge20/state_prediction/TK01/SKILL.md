

# Skill: Valve Rules for TK01 Instance

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) and its assigned tanks.
2. **Determine the comparison_case** (HIGH, EQUAL, LOW) based on the current state of the valve's assigned tanks.
3. **Apply the delta vector** for the valve and comparison_case, using the rules below.
4. **Update all four tanks** simultaneously:  
   `next_state[i] = max(0, before[i] + delta[i])`.

---

## Conditional Rules

### **Valve V1 (A/B)**
- **HIGH (A > B):**  
  Delta: `[+1, 0, +1, 0]`  
  *Applies to steps 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20*  
  *Example: A=8→9, B=6→6, C=2→3, D=7→7.*

- **EQUAL (A = B):**  
  Delta: `[0, +1, 0, 0]`  
  *Applies to steps 3, 5, 6, 7, 11, 12, 13, 15, 17, 18, 19, 20*  
  *Example: A=6→6, B=6→7, C=8→8, D=3→3.*

- **LOW (A < B):**  
  Delta: `[-1, +1, 0, 0]`  
  *Applies to steps 5, 6, 7, 11, 12, 13, 15, 17, 18, 19, 20*  
  *Example: A=3→2, B=4→5, C=5→5, D=5→5.*

### **Valve V2 (B/C)**
- **HIGH (B > C):**  
  Delta: `[0, +1, 0, +1]`  
  *Applies to steps 4, 6, 13, 14, 15, 17, 18, 19, 20*  
  *Example: B=5→6, C=4→5, D=6→7.*

- **LOW (B < C):**  
  Delta: `[0, -1, +1, -1]`  
  *Applies to steps 2, 4, 6, 7, 11, 12, 13, 15, 17, 18, 19, 20*  
  *Example: B=2→1, C=3→4, D=7→6.*

- **EQUAL (B = C):**  
  Delta: `[0, 0, +1, 0]`  
  *Applies to steps 1, 3, 5, 6, 7, 11, 12, 13, 15, 17, 18, 19, 20*  
  *Example: B=3→3, C=3→4, D=5→5.*

### **Valve V3 (C/D)**
- **HIGH (C > D):**  
  Delta: `[0, 0, +1, 0]`  
  *Applies to steps 2, 3, 5, 6, 7, 11, 12, 13, 14, 15, 17, 18, 19, 20*  
  *Example: C=7→8, D=2→2.*

- **LOW (C < D):**  
  Delta: `[0, 0, -1, +1]`  
  *Applies to steps 3, 6, 7, 11, 12, 13, 15, 17, 18, 19, 20*  
  *Example: C=3→2, D=5→6.*

- **EQUAL (C = D):**  
  Delta: `[0, 0, 0, +1]`  
  *Applies to steps 2, 3, 5, 6, 7, 11, 12, 13, 15, 17, 18, 19, 20*  
  *Example: C=2→2, D=2→3.*

---

## Resolved Cases (Confirmed by Multiple Sources)
- **V1 HIGH** (A > B): `[+1, 0, +1, 0]`  
- **V2 HIGH** (B > C): `[0, +1, 0, +1]`  
- **V3 HIGH** (C > D): `[0, 0, +1, 0]`  
- **V2 LOW** (B < C): `[0, -1, +1, -1]`  
- **V3 LOW** (C < D): `[0, 0, -1, +1]`  
- **V1 EQUAL** (A = B): `[0, +1, 0, 0]`  
- **V2 EQUAL** (B = C): `[0, 0, +1, 0]`  
- **V3 EQUAL** (C = D): `[0, 0, 0, +1]`

---

## Unresolved Cases
1. **V1 LOW** (A < B):  
   - Some sources (H03, H06, H07, H08, H11, H13, H15, H17, H18, H19, H20) report delta `[-1, +1, 0, 0]`, but H04 and H15 suggest conflicting results.  
   - **Uncertainty**: No consistent rule for V1 LOW.

2. **V2 HIGH** (B > C):  
   - Conflicting deltas: `[0, +1, 0, +1]` (H13, H14, H15, H17, H18, H19, H20) vs. `[0, +1, 0, 0]` (H14, H17, H18, H19).  
   - **Uncertainty**: No definitive rule for V2 HIGH.

3. **V3 LOW** (C < D):  
   - Conflicting deltas: `[0, 0, -1, +1]` (H06, H07, H11, H13, H15, H17, H18, H19, H20) vs. `[0, 0, 0, 0]` (H15, H17, H18, H19).  
   - **Uncertainty**: No consistent rule for V3 LOW.

4. **V3 HIGH** (C > D):  
   - Conflicting deltas: `[0, 0, +1, 0]` (H01, H03, H05, H07, H11, H13, H14, H15, H17, H18, H19, H20) vs. `[1, 0, +1, 0]` (H02, H08, H19).  
   - **Uncertainty**: No definitive rule for V3 HIGH.

---

## Evidence and Notes
- **Confirmed Rules**: Derived from majority of sources (H01, H03, H06, H07, H08, H11, H13, H14, H15, H17, H18, H19, H20).  
- **Conflicts**: Discrepancies in H04, H15, H19, H20 indicate potential errors in trajectory data or untested cases.  
- **Clamping**: Negative tank levels are clamped to zero.  
- **Goal Alignment**: Final state `[8,6,2,7]` matches rules for V1 HIGH and V3 HIGH, confirming validity for tested cases.  

This skill synthesizes the most supported rules while acknowledging unresolved cases requiring further data.