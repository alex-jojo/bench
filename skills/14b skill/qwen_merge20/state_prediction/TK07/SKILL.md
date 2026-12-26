

# Valve Action Rules for TK07 Instance

This skill defines the deterministic behavior of valves V1, V2, and V3 based on observed patterns across 20 trajectories. Rules apply only when the comparison between connected tanks matches the specified case (HIGH, EQUAL, LOW). Unresolved cases are explicitly noted.

---

## **Application Procedure**

1. **Identify the specified valve** (V1, V2, or V3).
2. **Determine the comparison case** for the valve's connected tanks:
   - **HIGH**: Left tank > Right tank
   - **EQUAL**: Left tank == Right tank
   - **LOW**: Left tank < Right tank
3. **Look up the change vector** for the valve and comparison case.
4. **Apply the delta** to all four tanks simultaneously:
   ```python
   next_state[i] = max(0, before[i] + delta[i])
   ```

---

## **Supported Rules**

### **V1 (A-B Valve)**
- **HIGH (A > B):** `[0, -1, +1, 0]`  
  - B decreases by 1, C increases by 1 (observed in H01, H04, H06, H07, H11, H12, H13, H15, H17, H18, H20).
- **LOW (A < B):** `[0, -1, 0, 0]`  
  - B decreases by 1 (observed in H01, H03, H05, H06, H07, H08, H09, H12, H13, H15, H16, H19, H20).
- **EQUAL (A = B):** **Unresolved**  
  - Conflicting deltas: `[+1, +1, 0, -1]` (H01, H05, H12) vs `[+1, +1, 0, 0]` (H05). No consensus.

---

### **V2 (B-C Valve)**
- **HIGH (B > C):** `[0, 0, -1, 0]`  
  - C decreases by 1 (observed in H04, H06, H11, H13, H16, H17, H18, H19, H20).
- **EQUAL (B = C):** `[-1, 0, 0, +1]`  
  - A decreases by 1, D increases by 1 (observed in H01, H06, H12, H14, H16, H18, H20).
- **LOW (B < C):** `[-1, +1, -1, 0]`  
  - A decreases by 1, B increases by 1, C decreases by 1 (observed in H01, H02, H03, H04, H06, H07, H09, H12, H13, H15, H16, H17, H18, H19, H20).

---

### **V3 (C-D Valve)**
- **HIGH (C > D):** `[+1, -1, +1, 0]`  
  - A increases by 1, B decreases by 1, C increases by 1 (observed in H10, H11, H13, H17, H18, H19, H20).
- **EQUAL (C = D):** **Unresolved**  
  - Conflicting deltas: `[0, +1, +1, 0]` (H10, H13, H17, H18, H20) vs `[-1, 0, 0, +1]` (H02). No consensus.
- **LOW (C < D):** `[0, -1, 0, 0]`  
  - B decreases by 1 (observed in H01, H02, H03, H05, H06, H07, H08, H09, H10, H12, H13, H14, H15, H16, H17, H18, H19, H20).

---

## **Unresolved Cases**

- **V1 (A-B):** EQUAL comparison case (no consensus on delta).
- **V3 (C-D):** EQUAL comparison case (no consensus on delta).

---

## **Notes**

- **Clamping Rule:** Any tank level below zero is set to zero.
- **Unresolved Cases:** Do not assume behavior for untested scenarios (e.g., V1 EQUAL, V3 EQUAL).
- **Conflict Resolution:** Conflicts in rules (e.g., V3 EQUAL) are unresolved and require further testing.

---

## **Example**

**Input:**  
- Valve: V2  
- Before: `[5, 3, 3, 7]` (B=3, C=3 → EQUAL)  

**Action:**  
- Apply `[-1, 0, 0, +1]`  
- Result: `[4, 3, 3, 8]`  

**Input:**  
- Valve: V3  
- Before: `[10, 4, 5, 5]` (C=5, D=5 → EQUAL)  

**Action:**  
- **Unresolved**: No rule for V3 EQUAL. **Do not apply any delta.**