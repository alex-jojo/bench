

# Skill: Valve Effects Based on Tank Comparisons (Instance: TK04)

## Application Procedure
1. **Identify the active valve** (V1, V2, or V3) based on the problem's instruction (only one valve opens).
2. **Compare the assigned tanks** for the active valve:
   - **V1 (A, B):** Compare A and B.
   - **V2 (B, C):** Compare B and C.
   - **V3 (C, D):** Compare C and D.
3. **Apply the corresponding rule** based on the comparison result (HIGH, EQUAL, or LOW).
4. **Update all tanks simultaneously** according to the valve's effect. If a tank's level becomes negative, set it to zero.

---

## Conditional Rules

### **V1 (A, B)**
- **HIGH (A > B):**  
  - A increases by **+1**, B remains unchanged.  
  - **C and D remain unchanged** (per majority evidence).  
- **LOW (A < B):**  
  - B increases by **+1**, A remains unchanged.  
- **EQUAL (A = B):**  
  - A decreases by **-1**, B remains unchanged.  
  - **C and D remain unchanged** (supported by H01, H04, H18).  

### **V2 (B, C)**
- **HIGH (B > C):**  
  - B decreases by **-1**, C increases by **+1**.  
  - **A and D remain unchanged** (supported by H01, H04, H07, H18).  
- **EQUAL (B = C):**  
  - B and C both increase by **+1**.  
- **LOW (B < C):**  
  - **Unresolved**:  
    - Some sources (H02, H08, H19) suggest D increases by **+1**.  
    - Others (H01, H07, H18) indicate no effect on non-assigned tanks.  
    - **Conflict**: Trajectory steps (e.g., H08) show D increasing when V2 is opened, contradicting the valve's assigned tanks (B, C).  

### **V3 (C, D)**
- **LOW (C < D):**  
  - C increases by **+1**, D decreases by **-1**.  
- **HIGH (C > D):**  
  - D increases by **+1**, C remains unchanged.  
- **EQUAL (C = D):**  
  - **Unresolved**:  
    - Some sources (H01, H04, H18) suggest D increases by **+1**.  
    - Others (H02, H07, H18) indicate no effect.  
    - **Conflict**: Trajectory steps (e.g., H08) show D increasing when V3 is opened, but no clear rule for EQUAL.  

---

## Resolved Cases
- **V1 HIGH**: A increases by 1 (H01, H04, H07, H18).  
- **V2 HIGH**: B decreases by 1, C increases by 1 (H01, H04, H07, H18).  
- **V3 LOW**: C increases by 1, D decreases by 1 (H01, H04, H07, H18).  

---

## Unresolved Cases
1. **V2 LOW (B < C)**:  
   - **Conflict**: Trajectory steps (e.g., H08, H19) show D increases by 1 when V2 is opened, but the valve is assigned to B and C.  
   - **Evidence**: H08, H19 suggest D increases, but H01, H07, H18 imply no effect on non-assigned tanks.  

2. **V3 EQUAL (C = D)**:  
   - **Conflict**: Some sources (H01, H04, H18) suggest D increases by 1, others (H02, H07, H18) indicate no effect.  

3. **V1 EQUAL (A = B)**:  
   - **Conflict**: H01, H04, H18 suggest A decreases by 1, but H02, H07, H18 show no evidence for this case.  

4. **V2 EQUAL (B = C)**:  
   - **Conflict**: H04, H07, H18 suggest both B and C increase by 1, but H01, H02, H18 show no evidence for this case.  

5. **V3 HIGH (C > D)**:  
   - **Conflict**: H01, H04, H18 suggest D increases by 1, but H02, H07, H18 show no evidence for this case.  

---

## Notes
- **All changes are applied simultaneously** to all tanks, even if the valve only affects its assigned pair.  
- **Negative tank levels are clamped to zero** after applying changes.  
- **Trajectory inconsistencies** (e.g., H08, H19) suggest untested scenarios where valves affect non-assigned tanks, but these are not supported by the problem's constraints.  

---

## Example
**Before**: [A=5, B=3, C=2, D=4]  
**Active Valve**: V2 (B=3, C=2 → B > C)  
**Comparison**: HIGH  
**After**: [A=5, B=2, C=3, D=4]  

**Explanation**:  
- B decreases by 1 (3 → 2), C increases by 1 (2 → 3).  
- A and D remain unchanged.