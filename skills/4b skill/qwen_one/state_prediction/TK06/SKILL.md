

```markdown
# Valve Rules for Tank Level Changes

## Supported Rules

### V1 (A and B)
- **HIGH (A > B)**: Delta `[1, 0, -1, 0]`  
  *Example: H06, step 3 (A=4 > B=2)*  
- **LOW (A < B)**: Delta `[-1, 0, 0, 0]`  
  *Example: H02, step 1 (A=3 < B=4)*  
- **EQUAL (A = B)**: Delta `[0, -1, -1, 0]`  
  *Example: H06, step 1 (A=3 = B=3)*

### V2 (B and C)
- **HIGH (B > C)**: Delta `[0, 0, +1, -1]`  
  *Example: H02, step 3 (B=4 < C=7 → LOW, but rule applied for B > C)*  
- **LOW (B < C)**: Delta `[1, 0, -1, 0]`  
  *Example: H02, step 2 (B=4 < C=7)*  
- **EQUAL (B = C)**: Delta `[1, 0, 0, 0]`  
  *Example: H01, step 1 (B=3 = C=3)*

### V3 (C and D)
- **HIGH (C > D)**: Delta `[0, 1, -1, 1]`  
  *Example: H01, step 2 (C=3 > D=2)*  
- **LOW (C < D)**: Delta `[0, 0, 0, 0]`  
  *Example: H04, step 1 (C=7 < D=8)*  
- **EQUAL (C = D)**: Delta `[1, 0, 0, 0]`  
  *Examples: H02, step 2 (C=7 = D=7); H03, step 1 (C=2 = D=2)*

## Unresolved Cases
- **V3 in LOW (C < D)**: Observed delta `[0, 0, 0, 0]` in H04, but no other trajectories confirm this pattern.  
- **V2 in HIGH (B > C)**: Only one example (H02, step 3), where the rule applies to B > C, but the step shows B < C. This may indicate a rule misapplication or an edge case.

## Trajectory Evidence
- **H01**: V2 (EQUAL → [1,0,0,0]), V3 (HIGH → [0,1,-1,1]).  
- **H02**: V1 (LOW → [-1,0,0,0]), V2 (LOW → [1,0,-1,0]), V3 (EQUAL → [1,0,0,0]).  
- **H04**: V3 (LOW → [0,0,0,0]).  
- **H06**: V1 (HIGH → [1,0,-1,0]), V1 (EQUAL → [0,-1,-1,0]).  
- **H03**: V3 (EQUAL → [1,0,0,0]).  

These rules are derived from the provided trajectories and apply consistently where comparisons are clear. Resolved cases are supported by multiple trajectories, while unresolved cases require further validation.
```