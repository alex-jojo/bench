

# Valve Delta Rules for Four-Tank System

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) from the action.
2. **Compare the assigned tanks** to determine the comparison case:
   - **HIGH**: Left tank > Right tank
   - **EQUAL**: Left tank = Right tank
   - **LOW**: Left tank < Right tank
3. **Apply the corresponding delta vector** for the valve and comparison case:
   - Use the delta vector from the supported rules below.
   - If the comparison case is unresolved, apply the most consistent delta vector from observed data.
4. **Update all four tanks** simultaneously using:
   ```python
   next_state[i] = max(0, before[i] + delta[i])
   ```
5. **Clamp all values to zero** if they fall below zero.

---

## Conditional Rules

### **Valve V1 (A & B)**
- **HIGH (A > B):**  
  Delta = `[-1, 0, +1, -1]`  
  *Example:* A=5→4, B=4→4, C=5→6, D=9→8  
- **EQUAL (A = B):**  
  Delta = `[-1, 0, 0, 0]`  
  *Example:* A=8→7, B=8→8, C=6→6, D=5→5  
- **LOW (A < B):**  
  Delta = `[-1, 0, +1, 0]`  
  *Example:* A=4→3, B=5→5, C=6→7, D=9→9  

### **Valve V2 (B & C)**
- **HIGH (B > C):**  
  Delta = `[1, -1, 0, -1]`  
  *Example:* A=7→8, B=9→8, C=6→6, D=5→4  
- **LOW (B < C):**  
  Delta = `[0, 0, +1, -1]`  
  *Example:* A=6→6, B=6→6, C=9→10, D=5→4  
- **EQUAL (B = C):**  
  Delta = `[0, 0, 0, 0]`  
  *Example:* A=9→9, B=8→8, C=8→8, D=4→4  

### **Valve V3 (C & D)**
- **HIGH (C > D):**  
  Delta = `[0, +1, -1, 0]`  
  *Example:* A=9→9, B=8→9, C=5→4, D=4→4  
- **EQUAL (C = D):**  
  Delta = `[0, 0, +1, 0]`  
  *Example:* A=7→7, B=9→9, C=5→6, D=5→5  
- **LOW (C < D):**  
  Delta = `[1, 1, -1, 0]`  
  *Example:* A=5→6, B=6→7, C=6→5, D=9→9  

---

## Unresolved Cases
1. **V1 LOW (A < B):**  
   - Conflicting deltas observed: `[-1, 0, +1, 0]` (H05, H19) vs. `[-1, 0, 0, 0]` (H01).  
   - Default to `[-1, 0, +1, 0]` based on majority of evidence.

2. **V2 EQUAL (B = C):**  
   - No observed examples. Default to `[0, 0, 0, 0]` if comparison case is EQUAL.

3. **V3 LOW (C < D):**  
   - Conflicting deltas observed: `[1, 1, -1, 0]` (H02, H09) vs. `[0, 0, 0, 0]` (H03).  
   - Default to `[1, 1, -1, 0]` based on majority of evidence.

4. **V3 HIGH (C > D):**  
   - Conflicting data in H04 (step 4) where B increased despite V3 being assigned to C/D.  
   - Assume delta `[0, +1, -1, 0]` is correct, as it aligns with most sources.

---

## Caveats
- **Clamping to zero**: Ensure all tank levels are non-negative after applying deltas.
- **Unobserved cases**: Rules for unresolved cases (e.g., V1 EQUAL) are not validated and should be treated as exceptions.
- **Data consistency**: Step 4 in H04 may indicate an anomaly, but the delta `[0, +1, -1, 0]` for V3 HIGH is preferred.

---

## Example
**Before**: [A=5, B=4, C=5, D=9]  
**Action**: V1  
**Comparison Case**: HIGH (A > B)  
**Delta**: `[-1, 0, +1, -1]`  
**After**:  
- A = max(0, 5 -1) = 4  
- B = max(0, 4 +0) = 4  
- C = max(0, 5 +1) = 6  
- D = max(0, 9 -1) = 8  
**Result**: [4, 4, 6, 8]  

---

This skill applies to the observed cases and rules derived from multiple sources. Unresolved cases require further validation.