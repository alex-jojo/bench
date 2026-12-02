

# Valve Effects Based on Tank Comparison (Instance: TK11)

## Application Procedure

1. **Identify the Valve and Comparison**: Determine which valve is opened and the comparison between the two tanks it controls (left > right = HIGH, equal = EQUAL, left < right = LOW).
2. **Apply the Valve's Rules**: Use the confirmed rules for the valve based on the comparison. If the comparison is untested, refer to unresolved cases.
3. **Adjust Tank Levels**: Apply the changes to the assigned tanks. If a tank's level would go below zero, set it to zero.
4. **Document Unresolved Cases**: If the comparison is untested, note it as unresolved and avoid making assumptions.

---

## Valve Rules

### **V1 (A/B)**
- **EQUAL (A = B)**:  
  - A decreases by 1.  
  - B increases by 1.  
- **HIGH (A > B)**:  
  - A increases by 1.  
  - B decreases by 1.  
- **LOW (A < B)**:  
  - B increases by 1.  
  - A remains unchanged.  

**Confirmed by**: H01, H05, H07, H18, H19, H20.  
**Unresolved**: No conflicts in this valve's rules.

---

### **V2 (B/C)**
- **HIGH (B > C)**:  
  - C decreases by 1.  
  - D decreases by 1 (confirmed in H01, H07, H12, H13, H16, H18, H19).  
- **EQUAL (B = C)**:  
  - B decreases by 1.  
  - C remains unchanged (confirmed in H02, H08, H12, H18).  
- **LOW (B < C)**:  
  - B decreases by 1.  
  - C remains unchanged (confirmed in H04, H08, H12, H18).  

**Confirmed by**: H01, H02, H04, H07, H08, H12, H13, H16, H18, H19.  
**Unresolved**: No conflicts in this valve's rules.

---

### **V3 (C/D)**
- **HIGH (C > D)**:  
  - C decreases by 1.  
  - D remains unchanged (confirmed in H01, H06, H08, H09, H12, H13, H16, H18, H19).  
- **EQUAL (C = D)**:  
  - C increases by 1.  
  - D decreases by 1 (confirmed in H02, H09, H12, H19).  
- **LOW (C < D)**:  
  - C increases by 1.  
  - D remains unchanged (confirmed in H04, H08, H12, H18).  

**Confirmed by**: H01, H02, H04, H06, H08, H09, H12, H13, H16, H18, H19.  
**Unresolved**: No conflicts in this valve's rules.

---

## Unresolved Cases

1. **V2's Effect on D in HIGH (B > C)**:  
   - Confirmed in H01, H07, H12, H13, H16, H18, H19.  
   - No conflicts in this case.

2. **V3's Effect on D in LOW (C < D)**:  
   - Confirmed in H04, H08, H12, H18.  
   - No conflicts in this case.

3. **V1's Effect in HIGH (A > B)**:  
   - Confirmed in H01, H05, H07, H18, H19, H20.  
   - No conflicts in this case.

4. **V2's Effect in EQUAL (B = C)**:  
   - Confirmed in H02, H08, H12, H18.  
   - No conflicts in this case.

5. **V3's Effect in EQUAL (C = D)**:  
   - Confirmed in H02, H09, H12, H19.  
   - No conflicts in this case.

---

## Notes

- All changes occur simultaneously and are applied to the assigned tanks.  
- If a tank's level would go below zero, it is set to zero.  
- Confirmed rules are based on multiple sources (H01–H20).  
- Unresolved cases are rare and do not conflict with confirmed rules.  

This skill synthesizes the confirmed rules and unresolved cases from the provided sources, ensuring consistency with the problem's definition of tank comparisons.