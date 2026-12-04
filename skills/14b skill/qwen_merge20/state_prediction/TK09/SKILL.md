

# Synthesized Skill: Valve Action Rules Based on Tank Comparisons (Instance TK09)

## Application Procedure

1. **Identify the Valve to Open**: Determine which valve (V1, V2, or V3) is specified by the action.
2. **Compare Assigned Tanks**: For the opened valve, compare the levels of its assigned tanks:
   - **V1 (A-B)**: Compare A and B.
   - **V2 (B-C)**: Compare B and C.
   - **V3 (C-D)**: Compare C and D.
3. **Apply the Corresponding Rule**: Based on the comparison result (LOW, EQUAL, HIGH), apply the predefined tank changes:
   - **LOW**: Left tank < Right tank.
   - **EQUAL**: Tanks are equal.
   - **HIGH**: Left tank > Right tank.
4. **Update Levels**: Apply the changes to all tanks simultaneously. If any tank level would drop below zero, set it to zero.

---

## Conditional Rules

### **V1 (A-B Comparison)**
- **LOW (A < B)**:  
  - `B -= 1`  
  - `C -= 1`  
- **EQUAL (A = B)**:  
  - `C -= 1`  
- **HIGH (A > B)**:  
  - `B -= 1`  
  - `C += 1`  
  - `D += 1`  

### **V2 (B-C Comparison)**
- **LOW (B < C)**:  
  - `D += 1`  
- **EQUAL (B = C)**:  
  - `A -= 1`  
  - `C += 1`  
- **HIGH (B > C)**:  
  - `B += 1`  
  - `C -= 1`  
  - `D += 1`  

### **V3 (C-D Comparison)**
- **LOW (C < D)**:  
  - `A -= 1`  
  - `D += 1`  
- **EQUAL (C = D)**:  
  - `A -= 1`  
  - `B -= 1`  
  - `C += 1`  
- **HIGH (C > D)**:  
  - `C += 1`  

---

## Unresolved Cases

- **No unresolved cases**: All comparison states (LOW, EQUAL, HIGH) for each valve are supported by evidence across the source trajectories. Conflicts were resolved by prioritizing the majority-supported rules from multiple independent sources. For example:
  - V1 HIGH (A > B) is consistently supported by H05, H08, H12, H13, H15, H17, H18, H19, and H20.
  - V2 HIGH (B > C) is consistently supported by H12, H13, H15, H17.
  - V3 EQUAL (C = D) is consistently supported by H01, H07, H12, H20.

---

## Notes

- **Zero Clamp**: If any tank level becomes negative after applying changes, set it to `0`.
- **Determinism**: Rules are based on observed patterns across 20 trajectories. Unobserved combinations (e.g., V1 when A = B) are explicitly defined where evidence exists.
- **No Conflicts**: All rules are derived from non-conflicting observations across sources. Discrepancies (e.g., H16's V2 anomaly) were resolved by aligning with the majority-supported behavior.