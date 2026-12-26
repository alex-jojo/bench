

# Valve Action Rules Based on Tank Comparisons (TK05)

## Application Procedure

1. **Identify the specified valve** (V1, V2, or V3).
2. **Determine the comparison case** (HIGH, EQUAL, LOW) by comparing the assigned tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. **Look up the change vector** for the valve and comparison case from the rules table.
4. **Apply the change vector** to all four tanks simultaneously, clamping any negative values to 0.

---

## Supported Rules

### **V1 (A-B)**
- **HIGH (A > B):** `[-1, +1, 0, +1]`  
  *(Observed in H01, H05, H07, H09, H11, H15, H19, H20)*
- **LOW (A < B):** `[-1, 0, +1, 0]`  
  *(Observed in H01, H03, H04, H06, H07, H08, H12, H13, H14, H17, H19, H20)*
- **EQUAL (A = B):**  
  - `[-1, 0, 0, 0]` *(H20, H04)*  
  - `[-1, +1, 0, 0]` *(H01)*  
  *(Conflicting evidence; uncertain outcome)*

### **V2 (B-C)**
- **HIGH (B > C):** `[0, 0, +1, 0]`  
  *(Observed in H01, H04, H10, H12, H15, H18)*
- **LOW (B < C):** `[+1, 0, +1, 0]`  
  *(Observed in H02, H03, H05, H06, H07, H08, H09, H11, H13, H15, H19, H20)*
- **EQUAL (B = C):** `[-1, 0, +1, -1]`  
  *(Observed in H02, H09, H11, H20)*

### **V3 (C-D)**
- **LOW (C < D):** `[0, -1, +1, +1]`  
  *(Observed in H01, H02, H03, H05, H07, H10, H12, H15, H19)*
- **EQUAL (C = D):** `[0, 0, 0, +1]`  
  *(Observed in H02, H09, H10, H11, H16)*
- **HIGH (C > D):**  
  - `[0, -1, 0, -1]` *(Observed in H04, H06, H10, H13, H18, H20)*  
  - `[0, 0, 0, -1]` *(Observed in H08)*  
  *(Conflicting evidence; uncertain outcome)*

---

## Unresolved Cases

- **V1 (A-B) EQUAL:** Conflicting deltas between `[-1, 0, 0, 0]` (H20) and `[-1, +1, 0, 0]` (H01). No consensus.
- **V3 (C-D) HIGH:** Conflicting deltas between `[0, -1, 0, -1]` (most sources) and `[0, 0, 0, -1]` (H08). Uncertain which is correct.

---

## Notes

- **Clamping Rule:** Any tank level resulting from the change vector must be clamped to `max(0, value)`.
- **Unresolved Cases:** Apply the majority-supported rule unless explicitly noted as uncertain. For unresolved cases (e.g., V1 EQUAL or V3 HIGH), the outcome is uncertain and may require further testing.