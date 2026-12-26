

```markdown
# Valve Action Skill for TK07 Instance

## Application Procedure

1. **Identify the valve to open (V1, V2, V3)** and compare the assigned tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. **Determine the comparison state** (HIGH, EQUAL, LOW) for the assigned tanks.
3. **Apply the corresponding rule** for the valve and state.
4. **Adjust tank levels**:
   - Apply all changes simultaneously.
   - Clamp any negative levels to 0.
5. **Proceed** to the next action or goal.

---

## Conditional Rules

### **V1 (A-B comparison)**

- **HIGH (A > B):**
  - Decrease B by 1.
  - Increase C by 1.
  - *Evidence:* H01, H05, H12, H17, H19, H20.

- **EQUAL (A = B):**
  - **[Conflicting Rules]**  
    - *Majority Rule (H01, H02, H18):* Increase A and B by 1; decrease D by 1.  
    - *Exception (H12):* Increase A and B by 1; decrease C and D by 1.  
    - *Unresolved:* Conflicting outcomes for EQUAL. Apply majority rule unless evidence contradicts.

- **LOW (A < B):**
  - Decrease B by 1.
  - *Evidence:* H02, H06, H07, H08, H12, H15, H16, H17, H18, H19, H20.

---

### **V2 (B-C comparison)**

- **HIGH (B > C):**
  - Decrease C by 1.
  - *Evidence:* H01, H11, H17, H19.

- **EQUAL (B = C):**
  - Decrease A by 1.
  - Increase D by 1.
  - *Evidence:* H01, H06, H12, H14, H16.

- **LOW (B < C):**
  - Decrease A by 1.
  - Increase B by 1.
  - Decrease C by 1.
  - *Evidence:* H06, H09, H12, H14, H15, H16, H17, H19, H20.

---

### **V3 (C-D comparison)**

- **HIGH (C > D):**
  - Increase A by 1.
  - Decrease B by 1 (clamp to 0 if negative).
  - Increase C by 1.
  - *Evidence:* H10, H11, H13, H17, H18, H19.

- **EQUAL (C = D):**
  - Increase B by 1.
  - Increase C by 1.
  - *Evidence:* H03, H10, H11, H13, H17, H18, H19.

- **LOW (C < D):**
  - Decrease B by 1 (clamp to 0 if negative).
  - *Evidence:* H01, H06, H12, H14, H15, H16, H17, H18, H19, H20.

---

## Unresolved Cases

- **V1 (EQUAL):**  
  - Conflicting rules between H01/H02 (A+1, B+1, D-1) and H12 (A+1, B+1, C-1, D-1).  
  - Apply majority rule unless further evidence contradicts.

- **V3 (EQUAL/HIGH):**  
  - No observed conflicts; rules are consistent across sources.

- **V2 (HIGH):**  
  - No observed conflicts; rules are consistent across sources.

- **V1 (LOW):**  
  - No observed conflicts; rules are consistent across sources.

- **V2 (LOW):**  
  - No observed conflicts; rules are consistent across sources.

- **V3 (LOW):**  
  - No observed conflicts; rules are consistent across sources.

---

## Notes

- **Clamping:** Any negative tank level is set to 0 after applying changes.
- **Unresolved Cases:** Apply observed rules strictly for tested states. Avoid assumptions for untested scenarios (e.g., V1 EQUAL in H12).
- **Trajectory Evidence:** Rules are derived from multiple trajectories (H01–H20) with overlapping and conflicting data. Conflicts are noted explicitly.
```