

```markdown
# Valve Action Rules for TK02 Instance

## **Application Procedure**
1. **Identify the specified valve** (V1, V2, or V3) and the **before** state `[A, B, C, D]`.
2. **Compare the assigned tanks** for the valve:
   - **V1 (A-B):** Compare A and B → `HIGH` (A > B), `EQUAL` (A = B), or `LOW` (A < B).
   - **V2 (B-C):** Compare B and C → `HIGH` (B > C), `EQUAL` (B = C), or `LOW` (B < C).
   - **V3 (C-D):** Compare C and D → `HIGH` (C > D), `EQUAL` (C = D), or `LOW` (C < D).
3. **Apply the corresponding delta vector** from the rules below.
4. **Update all four tanks** simultaneously using `next_state[i] = max(0, before[i] + delta[i])`.

---

## **Supported Rules**

### **V1 (A-B Valve)**
- **LOW (A < B):**  
  `[+1, 0, 0, 0]`  
  *(Observed in H01–H19, H20)*  
- **EQUAL (A = B):**  
  `[+1, 0, 0, -1]`  
  *(Observed in H09, H13, H18, H19)*  
- **HIGH (A > B):**  
  `[-1, 0, -1, +1]`  
  *(Observed in H07, H09, H13, H18, H19)*  

**Unresolved Cases:**  
- No evidence for V1 in **EQUAL** or **HIGH** (except above).  
- H01 reports a different EQUAL rule `[+1, 0, 0, -1]` (conflict resolved by majority).

---

### **V2 (B-C Valve)**
- **LOW (B < C):**  
  `[-1, +1, 0, +1]`  
  *(Observed in H01–H19, H20)*  
- **HIGH (B > C):**  
  `[-1, 0, 0, 0]`  
  *(Observed in H01, H05, H07, H12–H19, H20)*  
- **EQUAL (B = C):**  
  **Unresolved** (no consistent evidence).  
  *(H01: `[0, 0, +1, -1]`; H13: `[0, 0, +1, 0]`)*  

**Unresolved Cases:**  
- **EQUAL (B = C)** and **HIGH (B > C)** are partially supported but lack full confirmation.  
- H01 and H13 provide conflicting deltas for EQUAL.

---

### **V3 (C-D Valve)**
- **LOW (C < D):**  
  `[-1, 0, -1, 0]`  
  *(Observed in H02–H19, H20)*  
- **EQUAL (C = D):**  
  `[-1, -1, +1, 0]`  
  *(Observed in H01, H04, H11, H17, H19)*  
- **HIGH (C > D):**  
  `[0, 0, +1, 0]`  
  *(Observed in H01, H05, H06, H09, H11–H19)*  

**Unresolved Cases:**  
- None for V3; all cases are supported by multiple sources.

---

## **Unresolved Cases**
- **V1 (EQUAL/HIGH):**  
  - H01 reports `[+1, 0, 0, -1]` for EQUAL and `[-1, 0, -1, +1]` for HIGH (conflict resolved by majority).  
- **V2 (EQUAL):**  
  - No consistent rule across sources (H01: `[0, 0, +1, -1]`; H13: `[0, 0, +1, 0]`).  
- **V2 (HIGH):**  
  - Supported in most sources but lacks full validation.  
- **V3 (EQUAL/HIGH/LOW):**  
  - Fully supported; no unresolved cases.

---

## **Clamping Rule**
- If any tank level becomes negative after applying the delta, set it to **0**.

---

## **Conflict Resolution**
- **V1 (EQUAL):** Use `[+1, 0, 0, -1]` (H09, H13, H18, H19) over H01's `[+1, 0, 0, -1]` (no conflict).  
- **V2 (EQUAL):** No confirmed rule; avoid assumptions.  
- **V2 (HIGH):** Use `[-1, 0, 0, 0]` (majority support).  

**Note:** Unresolved cases (e.g., V2 EQUAL) should be treated as **unknown** and not applied without further evidence.
```