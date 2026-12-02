

```markdown
# Skill: Valve Action Rules for Tank Level Adjustments (Instance TK03)

## Application Procedure
1. **Determine Comparison**: Before opening the specified valve, compare the levels of its assigned tanks (V1: A-B, V2: B-C, V3: C-D). Use `HIGH` if left > right, `EQUAL` if equal, and `LOW` if left < right.
2. **Apply Valve Rule**: Use the confirmed or inferred rule for the valve based on the comparison (see Conditional Rules below).
3. **Simultaneous Updates**: Adjust all four tanks (A, B, C, D) simultaneously according to the rule.
4. **Clamp Levels**: If any tank’s level drops below zero, set it to zero.

---

## Conditional Rules

### **Valve V1 (A and B)**
- **HIGH (A > B)**:  
  - **A increases by 1**  
  - **B remains unchanged**  
  - **C and D unchanged**  
  *(Confirmed in H02, H03, H05, H12, H15)*  
- **EQUAL (A = B)**:  
  - **Unresolved** (no observed data)  
- **LOW (A < B)**:  
  - **B increases by 1**  
  - **A remains unchanged**  
  *(Inferred from symmetry in H03, H05, H12)*  

### **Valve V2 (B and C)**
- **EQUAL (B = C)**:  
  - **A decreases by 1**  
  - **C decreases by 1**  
  - **B and D unchanged**  
  *(Confirmed in H01, H07, H10, H11)*  
- **HIGH (B > C)**:  
  - **D increases by 1**  
  - **B, C unchanged**  
  *(Confirmed in H01, H10, H11)*  
- **LOW (B < C)**:  
  - **B decreases by 1**  
  - **C increases by 1**  
  *(Confirmed in H02, H03, H05, H12)*  

### **Valve V3 (C and D)**
- **EQUAL (C = D)**:  
  - **A decreases by 1**  
  - **C decreases by 1**  
  - **D unchanged**  
  *(Confirmed in H01, H05, H10, H12)*  
- **LOW (C < D)**:  
  - **C increases by 1**  
  - **D unchanged**  
  *(Confirmed in H02, H03, H05, H12)*  
- **HIGH (C > D)**:  
  - **D increases by 1**  
  - **C unchanged**  
  *(Confirmed in H01, H10, H11)*  

---

## Unresolved Cases
- **V1 EQUAL (A = B)**: No observed data.  
- **V1 LOW (A < B)**: Inferred from symmetry but untested.  
- **V2 EQUAL (B = C)**: Confirmed (see above), but other cases like V2 HIGH/LOW are resolved.  
- **V3 HIGH (C > D)**: Confirmed (see above), but other cases like V3 EQUAL/LOW are resolved.  
- **V2 HIGH (B > C)**: Confirmed (see above), but other cases like V2 LOW/EQUAL are resolved.  
- **V3 EQUAL (C = D)**: Confirmed (see above), but other cases like V3 HIGH/LOW are resolved.  

---

## Notes
- **Clamping**: All tanks are clamped to zero if negative (e.g., A=0 → 0 after decrease).  
- **Simultaneous Changes**: All four tanks are updated at once, even if not directly connected to the valve.  
- **Conflicts**: Rules for unresolved cases (e.g., V1 EQUAL) are not guaranteed and require further validation.  
- **Edge Cases**: Trajectory anomalies (e.g., H08 Step 4) suggest potential untested interactions, but confirmed rules are consistent with observed data.  

This skill applies to the observed cases in the trajectory. Unresolved scenarios require additional testing.  
```