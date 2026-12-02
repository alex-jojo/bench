

# Synthesized Skill for Valve Actions in TK05

## Application Procedure
1. **Identify the valve** (V1, V2, or V3) to be opened.
2. **Compare the assigned tanks** for the valve:
   - V1: A vs. B
   - V2: B vs. C
   - V3: C vs. D
3. **Determine the comparison state** (HIGH, EQUAL, LOW).
4. **Apply the corresponding changes** from the supported rules below.
5. **Clamp any negative levels** to 0 after applying changes.

---

## Conditional Rules

### **V1 (A ↔ B)**
- **HIGH (A > B):**
  - Decrease A by 1.
  - Increase B by 1.
  *(Supported by H01, H07, H18, H19)*
- **EQUAL (A = B):**
  - Decrease A by 1.
  *(Supported by H04, H12, H20)*
- **LOW (A < B):**
  - **Conflict:** Some sources indicate:
    - Decrease A by 1, leave B unchanged *(H01, H07)*.
    - Decrease A by 1, increase C by 1 *(H12, H19)*.
  *(Unresolved: Inconsistent behavior for LOW. Use evidence from H12/H19 if available.)*

---

### **V2 (B ↔ C)**
- **HIGH (B > C):**
  - Increase C by 1.
  *(Supported by H04, H18)*
- **EQUAL (B = C):**
  - Decrease A by 1.
  - Increase C by 1.
  - Decrease D by 1.
  *(Supported by H02, H11, H20)*
- **LOW (B < C):**
  - Increase A by 1.
  - Increase C by 1.
  *(Supported by H05, H12, H13, H17, H20)*

---

### **V3 (C ↔ D)**
- **HIGH (C > D):**
  - Decrease B by 1.
  - Decrease D by 1.
  *(Supported by H06, H13, H14)*
- **EQUAL (C = D):**
  - Increase D by 1.
  *(Supported by H10, H12, H20)*
- **LOW (C < D):**
  - **Conflict:** Some sources indicate:
    - Increase C and D by 1 *(H01, H19)*.
    - Decrease B by 1, increase C and D by 1 *(H15, H20)*.
  *(Unresolved: Inconsistent behavior for LOW. Use evidence from H15/H20 if available.)*

---

## Unresolved Cases
1. **V1 (LOW):** Conflicting rules for A < B (A-1, B 0 vs. A-1, C+1).
2. **V3 (LOW):** Conflicting rules for C < D (C+1, D+1 vs. B-1, C+1, D+1).
3. **V2 (HIGH):** No evidence for B > C (only tested in H04, H18).
4. **V1 (EQUAL):** Limited evidence (only H04, H12, H20).
5. **V3 (EQUAL/LOW):** Limited or conflicting evidence for C = D or C < D.

---

## Notes
- **Clamping:** Ensure all levels ≥ 0 after applying changes.
- **Unresolved Cases:** Apply rules only for observed states. Avoid assumptions for untested scenarios (e.g., V1-HIGH, V2-HIGH, V3-HIGH).
- **Conflict Resolution:** Prioritize rules supported by multiple trajectories (e.g., H15/H20 for V3-LOW). If uncertain, flag as unresolved.