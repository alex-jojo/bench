

```markdown
# Valve Effects Based on Tank Comparisons

## Application Procedure
1. **Valve Opening:** When a valve is opened, compare the two assigned tanks (e.g., V1 compares A and B).
2. **Comparison Type:** Determine the relationship between the tanks:
   - **HIGH:** Left tank > Right tank.
   - **EQUAL:** Left tank = Right tank.
   - **LOW:** Left tank < Right tank.
3. **Apply Changes:** Based on the comparison, apply the corresponding tank-level changes.
4. **Clamp to Zero:** If any resulting tank level is below zero, set it to zero.
5. **Simultaneous Changes:** All changes occur at once.

---

## Rules for Each Valve

### **V1 (A and B)**
- **HIGH (A > B):**  
  - A increases by 1.  
  - B remains unchanged.  
- **LOW (A < B):**  
  - B decreases by 1.  
  - A remains unchanged.  
- **EQUAL (A = B):**  
  - No change to A or B.  

---

### **V2 (B and C)**
- **HIGH (B > C):**  
  - B decreases by 1.  
  - C remains unchanged.  
- **EQUAL (B = C):**  
  - B decreases by 1.  
  - C increases by 1.  
- **LOW (B < C):**  
  - C decreases by 1.  
  - B remains unchanged.  

**Unresolved Case:**  
- **V2's EQUAL case** (B = C) shows conflicting behavior in some instances. Some sources suggest C remains unchanged, while others indicate C increases by 1. Further evidence is needed to resolve this.

---

### **V3 (C and D)**
- **HIGH (C > D):**  
  - C decreases by 1.  
  - D remains unchanged.  
- **EQUAL (C = D):**  
  - D decreases by 1.  
  - C remains unchanged.  
- **LOW (C < D):**  
  - D decreases by 1.  
  - C remains unchanged.  

**Unresolved Case:**  
- **V3's EQUAL case** (C = D) shows inconsistent behavior in some instances. Some sources suggest D remains unchanged, while others indicate D decreases by 1. Further evidence is needed to resolve this.

---

## Notes
- **Consistency:** The rules are derived from the majority of sources, with some conflicts noted as unresolved.
- **Clamping:** All tank levels are clamped to zero if negative after applying changes.
- **Simultaneity:** All changes from a valve opening occur at once, not sequentially.

---

## Example
**Before Opening V2 (B=9, C=8):**  
- **Comparison:** B > C (HIGH).  
- **Changes:** B decreases by 1 → B=8, C remains 8.  
- **After Opening V2:** [A, 8, 8, D].

**Before Opening V3 (C=7, D=10):**  
- **Comparison:** C < D (LOW).  
- **Changes:** D decreases by 1 → D=9.  
- **After Opening V3:** [A, B, 7, 9].

---

## Unresolved Cases
1. **V2's EQUAL case** (B = C):  
   - Some sources suggest C increases by 1, others indicate C remains unchanged.  
   - **Unverified:** The exact behavior when B = C requires further observations.

2. **V3's EQUAL case** (C = D):  
   - Some sources suggest D remains unchanged, while others indicate D decreases by 1.  
   - **Unverified:** The exact behavior when C = D requires further observations.

3. **V2's LOW case** (B < C):  
   - In some instances, C remains unchanged despite the rule suggesting C decreases by 1.  
   - **Unverified:** The exact behavior when B < C may depend on additional factors.

---

## Supported Rules
- **V1** effects are consistent for HIGH and LOW comparisons.  
- **V2** effects are consistent for HIGH and LOW comparisons, with a conflicting EQUAL case.  
- **V3** effects are consistent for HIGH and LOW comparisons, with a conflicting EQUAL case.  
```