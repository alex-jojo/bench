

# Valve Effects Based on Tank Comparisons (TK01 Skill)

## Application Procedure
1. **Determine Comparison State**: Compare the levels of the tanks connected to the valve (left and right tanks). Use `HIGH` if left > right, `LOW` if left < right, and `EQUAL` if they match.
2. **Apply Valve Rules**: Use the rules below for the specified valve. All changes occur simultaneously, and tank levels are clamped to 0 if negative.
3. **Update Tank Levels**: Adjust the tanks based on the comparison state and valve rules.

## Conditional Rules
### Valve V1 (A and B)
- **HIGH (A > B)**:  
  - **A increases by 1**.  
  - **B remains unchanged**.  
- **LOW (A < B)**:  
  - **B increases by 1**.  
  - **A remains unchanged**.  
- **EQUAL (A = B)**:  
  - **B increases by 1**.  
  - **A remains unchanged**.  

### Valve V2 (B and C)
- **HIGH (B > C)**:  
  - **B increases by 1**.  
  - **C remains unchanged**.  
- **LOW (B < C)**:  
  - **B decreases by 1**.  
  - **C increases by 1**.  
- **EQUAL (B = C)**:  
  - **C increases by 1**.  
  - **B remains unchanged**.  

### Valve V3 (C and D)
- **HIGH (C > D)**:  
  - **C increases by 1**.  
  - **D remains unchanged**.  
- **LOW (C < D)**:  
  - **C decreases by 1**.  
  - **D increases by 1**.  
- **EQUAL (C = D)**:  
  - **D increases by 1**.  
  - **C remains unchanged**.  

## Unresolved Cases
1. **V1's EQUAL (A = B)**:  
   - Some sources suggest no change, while others indicate B increases. This rule assumes B increases based on majority evidence (e.g., H02, H03, H09).
2. **V2's EQUAL (B = C)**:  
   - Confirmed in H02, H03, H09, etc., where C increases. No contradictions observed.
3. **V3's EQUAL (C = D)**:  
   - Confirmed in H02, H03, H09, etc., where D increases. No contradictions observed.
4. **V1's LOW (A < B)**:  
   - All sources agree B increases. No unresolved cases.
5. **V2's LOW (B < C)**:  
   - All sources agree B decreases and C increases. No unresolved cases.
6. **V3's LOW (C < D)**:  
   - All sources agree C decreases and D increases. No unresolved cases.
7. **V1's HIGH (A > B)**:  
   - Confirmed in H01, H03, H04, H05, H07, etc. No unresolved cases.
8. **V2's HIGH (B > C)**:  
   - Confirmed in H02, H03, H05, H07, etc. No unresolved cases.
9. **V3's HIGH (C > D)**:  
   - Confirmed in H01, H02, H03, H04, H05, etc. No unresolved cases.

## Notes
- **Clamping**: If a tank's level would drop below 0 after adjustment, it is set to 0.
- **Simultaneous Changes**: All adjustments for the opened valve occur simultaneously.
- **Generalization**: Rules are based on observed patterns in multiple trajectories (H01–H20). Unresolved cases are explicitly noted and should be validated with further data.