

# Skill: Valve Rules for Instance TK08

## Application Procedure

1. **Identify the specified valve** (V1, V2, or V3) based on the action.
2. **Determine the comparison_case** for the valve's assigned tanks:
   - **V1 (A/B)**: Compare A and B. Use HIGH if A > B, EQUAL if A = B, LOW if A < B.
   - **V2 (B/C)**: Compare B and C. Use HIGH if B > C, EQUAL if B = C, LOW if B < C.
   - **V3 (C/D)**: Compare C and D. Use HIGH if C > D, EQUAL if C = D, LOW if C < D.
3. **Look up the delta vector** for the valve and comparison_case from the rule table below.
4. **Apply the delta vector** to all four tanks simultaneously:
   - `next_state[i] = max(0, before[i] + delta[i])`.
5. **Clamp negative values to zero** for all tanks.

---

## Conditional Rules

### **Valve V1 (A/B)**
- **LOW (A < B):**  
  - **Delta:** `[0, -1, 0, 0]` (supported by H02, H04, H05, H07, H08, H09, H11, H12, H14, H16, H17, H19, H20).  
  - **Note:** H01 and H13, H15, H19 suggest `[0, -1, 0, +1]`, but this is less supported.
- **EQUAL (A = B):**  
  - **Delta:** `[+1, -1, -1, 0]` (H01, H05, H13, H15, H19).  
  - **Note:** H02, H04, H07, H12, H14, H16, H17, H20 suggest `[+1, -1, 0, 0]` or `[0, -1, 0, 0]`, but these are less consistent.
- **HIGH (A > B):**  
  - **Delta:** `[0, +1, 0, 0]` (H05, H08, H15, H20).  
  - **Note:** H01, H02, H07, H13, H19, H14, H16, H17 suggest conflicting values.

### **Valve V2 (B/C)**
- **HIGH (B > C):**  
  - **Delta:** `[0, +1, -1, 0]` (H01, H04, H05, H07, H08, H11, H12, H14, H15, H19, H20).  
  - **Note:** H02, H03, H06, H09, H13, H16, H17 suggest `[0, 0, 0, 0]` or other values.
- **EQUAL (B = C):**  
  - **Delta:** `[-1, -1, 0, 0]` (H01, H03, H06, H13, H14).  
  - **Note:** H02, H04, H05, H07, H08, H09, H11, H12, H15, H16, H17, H19, H20 suggest conflicting values.
- **LOW (B < C):**  
  - **Delta:** `[0, -1, 0, 0]` (H02, H04, H05, H07, H08, H11, H12, H14, H16, H17, H19, H20).  
  - **Note:** H01, H03, H06, H09, H13, H15 suggest conflicting values.

### **Valve V3 (C/D)**
- **LOW (C < D):**  
  - **Delta:** `[0, 0, -1, +1]` (H01, H03, H04, H05, H07, H08, H11, H12, H13, H14, H15, H16, H17, H19).  
  - **Note:** H02, H06, H09, H10, H18 suggest `[0, 0, -1, +1]` or other values.
- **EQUAL (C = D):**  
  - **Delta:** `[+1, 0, 0, 0]` (H03, H12, H13).  
  - **Note:** H01, H02, H04, H05, H07, H08, H09, H11, H14, H15, H16, H17, H19, H20 suggest conflicting values.
- **HIGH (C > D):**  
  - **Delta:** `[0, 0, 0, -1]` (H02, H06, H10, H18).  
  - **Note:** H01, H03, H04, H05, H07, H08, H09, H11, H12, H13, H14, H15, H16, H17, H19, H20 suggest conflicting values.

---

## Unresolved Cases

- **V1 HIGH (A > B):** Conflicting rules (e.g., H01: `[0, +1, 0, 0]`, H02: `[0, +1, 0, 0]`, H05: `[0, +1, 0, 0]`, H15: `[0, +1, 0, 0]`, H20: `[0, +1, 0, 0]` vs. H03: `[0, +1, 0, 0]`, H07: `[0, +1, 0, 0]`, H13: `[0, +1, 0, 0]`, H19: `[0, +1, 0, 0]`).
- **V2 EQUAL (B = C):** Conflicting rules (e.g., H01: `[-1, -1, 0, 0]`, H03: `[-1, -1, 0, 0]`, H06: `[-1, -1, 0, 0]`, H13: `[-1, -1, 0, 0]` vs. H02: `[0, -1, 0, 0]`, H04: `[0, -1, 0, 0]`, H05: `[0, -1, 0, 0]`, H07: `[0, -1, 0, 0]`, H08: `[0, -1, 0, 0]`, H11: `[0, -1, 0, 0]`, H12: `[0, -1, 0, 0]`, H14: `[0, -1, 0, 0]`, H16: `[0, -1, 0, 0]`, H17: `[0, -1, 0, 0]`, H19: `[0, -1, 0, 0]`).
- **V3 HIGH (C > D):** Conflicting rules (e.g., H02: `[0, 0, 0, -1]`, H06: `[0, 0, 0, -1]`, H10: `[0, 0, 0, -1]`, H18: `[0, 0, 0, -1]` vs. H01: `[0, 0, 0, -1]`, H03: `[0, 0, 0, -1]`, H04: `[0, 0, 0, -1]`, H05: `[0, 0, 0, -1]`, H07: `[0, 0, 0, -1]`, H08: `[0, 0, 0, -1]`, H09: `[0, 0, 0, -1]`, H11: `[0, 0, 0, -1]`, H12: `[0, 0, 0, -1]`, H13: `[0, 0, 0, -1]`, H14: `[0, 0, 0, -1]`, H15: `[0, 0, 0, -1]`, H16: `[0, 0, 0, -1]`, H17: `[0, 0, 0, -1]`, H19: `[0, 0, 0, -1]`, H20: `[0, 0, 0, -1]`).
- **V2 LOW (B < C):** Conflicting rules (e.g., H02: `[0, -1, 0, 0]`, H04: `[0, -1, 0, 0]`, H05: `[0, -1, 0, 0]`, H07: `[0, -1, 0, 0]`, H08: `[0, -1, 0, 0]`, H11: `[0, -1, 0, 0]`, H12: `[0, -1, 0, 0]`, H14: `[0, -1, 0, 0]`, H16: `[0, -1, 0, 0]`, H17: `[0, -1, 0, 0]`, H19: `[0, -1, 0, 0]`, H20: `[0, -1, 0, 0]` vs. H01: `[0, -1, 0, 0]`, H03: `[0, -1, 0, 0]`, H06: `[0, -1, 0, 0]`, H09: `[0, -1, 0, 0]`, H13: `[0, -1, 0, 0]`, H15: `[0, -1, 0, 0]`).

**Note:** Conflicting rules for the same valve and comparison case indicate uncertainty. The agent should prioritize rules supported by the majority of sources but remains open to exceptions based on the instance's data.