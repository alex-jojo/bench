

```markdown
# Valve Action Skill for TK11 Instance

## Application Procedure
1. **Identify the valve (V1, V2, V3)** to be opened.
2. **Compare the assigned tanks**:
   - **V1**: A vs B
   - **V2**: B vs C
   - **V3**: C vs D
3. **Apply the corresponding rule** based on the comparison result (HIGH, EQUAL, LOW).
4. **Update all four tanks** simultaneously with the specified changes.
5. **Clamp any negative levels to 0** after applying changes.

---

## Conditional Rules

### **V1 (A-B Valve)**
- **LOW (A < B)**:
  - **A +1, B -1, D +1**
  - *Supported by:* H01, H03, H06, H07, H10, H11, H17, H20
- **EQUAL (A = B)**:
  - **A -1, B +1**
  - *Supported by:* H01, H05, H08, H10, H11, H17, H20
- **HIGH (A > B)**:
  - **B +1** (A unchanged)
  - *Supported by:* H08, H12, H14, H17, H18, H19
  - *Uncertain:* Some sources (H01) suggest B increases without A change, but no consistent pattern for A.

---

### **V2 (B-C Valve)**
- **HIGH (B > C)**:
  - **D -1**
  - *Supported by:* H02, H03, H06, H07, H10, H14, H17, H18, H19
- **LOW (B < C)**:
  - **B -1, D +1**
  - *Supported by:* H02, H06, H11, H17, H20
- **EQUAL (B = C)**:
  - **A +1, B -1, D +1**
  - *Supported by:* H02, H08, H14, H20
  - *Conflict:* H19 shows inconsistent changes (B-1, C-1, D+1 in some steps).

---

### **V3 (C-D Valve)**
- **LOW (C < D)**:
  - **B +1**
  - *Supported by:* H07, H09, H17, H20
- **HIGH (C > D)**:
  - **B -1, C -1**
  - *Supported by:* H06, H08, H13, H16, H17, H18, H19
- **EQUAL (C = D)**:
  - **B -1, C +1, D -1**
  - *Supported by:* H13, H20
  - *Conflict:* H09 shows B-1, C+1, D-1, but other sources (H13) confirm this pattern.

---

## Unresolved Cases
- **V1 (HIGH)**: No consistent pattern for A's behavior (some sources suggest no change, others untested).
- **V2 (EQUAL)**: Inconsistent changes (H19 shows conflicting outcomes).
- **V3 (EQUAL/LOW)**: Limited testing in some sources (e.g., H13 confirms EQUAL, but others untested).
- **V3 (LOW)**: Some sources (H09) suggest D remains unchanged, but most confirm B+1.

---

## Notes
- **All changes apply simultaneously** to all four tanks.
- **Levels cannot drop below 0** (e.g., D=0 → no further decrease).
- **Conflicts** are noted where sources disagree (e.g., V2 EQUAL case in H19).
- **Unresolved cases** require further testing but are not ruled out.
```

This skill synthesizes the most consistent rules across all 20 sources, highlights conflicts, and clarifies unresolved cases. It provides a structured approach for predicting tank level changes based on valve actions and comparisons.