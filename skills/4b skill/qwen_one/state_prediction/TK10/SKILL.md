

```markdown
# Skill: Valve Rules Inference

## Supported Rules

### V1 (A/B)
- **EQUAL**: [0, 1, 0, 0]  
  - **Trajectory**: H02 step 1 (before [7,7,5,5] → after [7,8,5,5])
  - **Trajectory**: H03 step 5 (before [2,2,5,11] → after [2,3,5,11])
- **LOW**: [0, -1, 0, 1]  
  - **Trajectory**: H02 step 2 (before [7,8,5,5] → after [7,7,5,6])
  - **Trajectory**: H03 step 1 (before [2,4,5,8] → after [2,3,5,9])
- **HIGH**: [1, 0, -1, 1]  
  - **Trajectory**: H04 step 5 (before [6,4,2,3] → after [7,4,1,4])

### V2 (B/C)
- **EQUAL**: [0, -1, 0, 1]  
  - **Trajectory**: H01 step 5 (before [7,4,4,7] → after [7,3,4,8])
  - **Trajectory**: H12 step 1 (before [4,6,6,4] → after [4,5,6,5])
- **LOW**: [0, 0, 0, 1]  
  - **Trajectory**: H01 step 3 (before [6,4,5,5] → after [6,4,5,6])
  - **Trajectory**: H07 step 3 (before [4,6,8,11] → after [4,6,8,12])
- **HIGH**: [1, -1, 0, -1]  
  - **Trajectory**: H02 step 6 (before [8,9,5,4] → after [9,8,5,3])
  - **Trajectory**: H09 step 2 (before [5,4,3,5] → after [6,3,3,4])

### V3 (C/D)
- **EQUAL**: [1, 1, 0, -1]  
  - **Trajectory**: H01 step 1 (before [5,2,6,6] → after [6,3,6,5])
  - **Trajectory**: H02 step 5 (before [7,8,5,5] → after [8,9,5,4])
- **HIGH**: [0, 1, -1, 0]  
  - **Trajectory**: H01 step 2 (before [6,3,6,5] → after [6,4,5,5])
  - **Trajectory**: H06 step 4 (before [7,8,5,5] → after [7,8,5,5])
- **LOW**: [0, 0, 0, -1]  
  - **Trajectory**: H03 step 2 (before [2,3,5,8] → after [2,3,5,8])
  - **Trajectory**: H08 step 4 (before [6,2,3,9] → after [6,2,3,8])

## Unresolved Cases
- **V1 HIGH**: H01 step 4 (before [7,4,4,7] → after [7,4,4,7]) shows delta [0,0,0,0], conflicting with H04 step 5's [1,0,-1,1]. This inconsistency suggests potential data anomalies or missing rules for HIGH cases.

## Applicability
Rules are consistent across most trajectories, with exceptions in H01 step 4 (V1 HIGH) and H12 step 3 (V3 EQUAL). The derived rules apply to all other steps in the provided trajectories.
```