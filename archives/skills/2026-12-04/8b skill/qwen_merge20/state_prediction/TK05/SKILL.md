

```markdown
# Skill: Valve Effects Based on Tank Comparisons (TK05)

## Application Procedure
1. **Compare Tanks**: Determine the relationship between the tanks connected to the specified valve (A-B for V1, B-C for V2, C-D for V3) using the "before" levels.
2. **Apply Valve Rules**: Use the conditional rules below to compute the resulting levels after the valve opens. All changes occur simultaneously.
3. **Clamp Levels**: If any tank level drops below zero, set it to zero.
4. **Output Result**: Provide the final [A, B, C, D] levels after the valve operation.

## Conditional Rules
### Valve V1 (A and B)
- **HIGH (A > B)**:  
  - A decreases by 1.  
  - B increases by 1.  
  *Example*: [5,4] → [4,5]  
- **EQUAL (A == B)**:  
  - A decreases by 1.  
  - B remains unchanged.  
  *Example*: [4,4] → [3,4]  
- **LOW (A < B)**:  
  - A decreases by 1.  
  - B remains unchanged.  
  *Example*: [3,4] → [2,4]  

### Valve V2 (B and C)
- **HIGH (B > C)**:  
  - C increases by 1.  
  - B remains unchanged.  
  *Example*: [8,7] → [8,8]  
- **EQUAL (B == C)**:  
  - B decreases by 1.  
  - C increases by 1.  
  *Example*: [8,8] → [7,9]  
- **LOW (B < C)**:  
  - C increases by 1.  
  - B remains unchanged.  
  *Example*: [1,4] → [1,5]  

### Valve V3 (C and D)
- **HIGH (C > D)**:  
  - D decreases by 1.  
  - C remains unchanged.  
  *Example*: [7,3] → [7,2]  
- **EQUAL (C == D)**:  
  - D increases by 1.  
  - C remains unchanged.  
  *Example*: [5,5] → [5,6]  
- **LOW (C < D)**:  
  - C increases by 1.  
  - D increases by 1.  
  *Example*: [4,8] → [5,9]  

## Unresolved Cases
- **V2 HIGH (B > C)**: Conflicting evidence in H01 (C increases) vs. H02 (C decreases). Requires further validation.  
- **V3 EQUAL (C == D)**: Observed in H02 and H04 (D increases), but H03 shows exceptions.  
- **V3 LOW (C < D)**: H03 contradicts expected behavior in step 5.  
- **V1 EQUAL (A == B)**: Confirmed in H01 and H04, but H05 lacks data.  

## Notes
- **Simultaneous Changes**: All tank adjustments apply at once.  
- **Clamping**: Levels cannot drop below zero.  
- **Generalization**: Rules apply to observed cases in trajectories (H01–H20). Unresolved scenarios require additional data.  
- **Exceptions**: H03’s step 5 and H07’s step 4 show discrepancies, possibly due to budget limits or untested rules.  

## Example
**Before**: [5,4,4,7]  
**Action**: V1 (A > B)  
**After**: [4,5,4,7]  
```  
```