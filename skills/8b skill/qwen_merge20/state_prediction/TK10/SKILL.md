

# Valve Adjustment Rules Based on Tank Comparisons

## Application Procedure

1. **Identify the Valve**: Determine which valve (V1, V2, V3) is to be opened.
2. **Compare Tanks**: For the valve's connected tanks (e.g., V1 compares A and B), evaluate the comparison:
   - **HIGH**: Left tank level > Right tank level
   - **EQUAL**: Left tank level == Right tank level
   - **LOW**: Left tank level < Right tank level
3. **Apply Rule**: Use the corresponding rule for the valve and comparison. All changes are applied simultaneously.
4. **Adjust Levels**: Modify the specified tanks as per the rule. Clamp any tank level to zero if it would drop below zero.
5. **Handle Unresolved Cases**: If the comparison is not covered by any rule, apply the default or note the unresolved case.

---

## Conditional Rules

### **Valve V1 (A and B)**
- **HIGH (A > B)**:  
  - **A increases by 1**.  
  - *Supported by H01, H09, H10, H15.*
- **LOW (A < B)**:  
  - **B decreases by 1**.  
  - *Supported by H03, H07, H11, H19.*
- **EQUAL (A == B)**:  
  - **B increases by 1** (H05, H07, H11, H19) or **no change** (H01, H09, H10, H15).  
  - *Conflict: Conflicting evidence for EQUAL case. Requires further testing.*

### **Valve V2 (B and C)**
- **HIGH (B > C)**:  
  - **B decreases by 1**, **D decreases by 1**.  
  - *Supported by H05, H09, H10, H11, H15.*  
- **LOW (B < C)**:  
  - **D increases by 1**.  
  - *Supported by H01, H03, H05, H11, H19.*  
- **EQUAL (B == C)**:  
  - **B decreases by 1**, **D increases by 1**.  
  - *Supported by H05, H10, H11, H19.*  
  - *Note: H09 and H15 suggest no change, but these are exceptions.*

### **Valve V3 (C and D)**
- **HIGH (C > D)**:  
  - **C decreases by 1**.  
  - *Supported by H01, H09, H10, H15.*  
- **LOW (C < D)**:  
  - **D decreases by 1**.  
  - *Supported by H03, H05, H09, H11, H19.*  
- **EQUAL (C == D)**:  
  - **D decreases by 1**.  
  - *Supported by H05, H10, H11, H19.*  
  - *Note: H10 suggests no change, but this is an exception.*

---

## Unresolved Cases

- **V1 EQUAL**: Conflicting rules (B increases vs no change).  
- **V2 HIGH**: Some sources mention **A increases**, **B decreases**, **D decreases** (H05), while others only specify **B and D** (H09, H10, H11, H15).  
- **V3 LOW**: Some sources suggest **D decreases** (H03, H05, H09, H11, H19), while H07 implies **D increases**.  
- **V2 EQUAL**: No observed data in some sources (H09, H15).  
- **V3 EQUAL**: Some sources suggest **D decreases** (H05, H10, H11, H19), while H10 implies **no change**.  

---

## Notes

- **Clamping**: If a tank's level drops below zero after adjustment, set it to zero.  
- **Untested Scenarios**: Rules for **EQUAL** comparisons and **LOW/HIGH** in reverse (e.g., V1 when A < B, V2 when B < C) remain untested.  
- **Anomalies**: Some steps (e.g., H07's V1 HIGH case) show unexpected changes, suggesting potential errors or untested rules.  
- **Consistency**: Rules are validated by observed trajectories but may not generalize to all scenarios.  

--- 

This skill provides a structured approach to valve adjustments based on observed patterns, while acknowledging unresolved cases that require further testing.