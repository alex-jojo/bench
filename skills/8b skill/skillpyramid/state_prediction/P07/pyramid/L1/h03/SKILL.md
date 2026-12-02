---
name: state-prediction-p07-h03
description: |
  Skill for Instance P07 with reused toggle operation
---

# Skill for Instance P07

## Glyph Transition Rules

### g1
**Rule**: [reuse skill: toggle-cell-state | when: clicking g1 cell | provides: state toggle]  
**Evidence**:  
- Clicking **G** (g1, value 0) toggles it to 1.  
- Clicking **I** (g1, value 1) toggles it to 0.  

### g2
**Rule**: [reuse skill: toggle-cell-state | when: clicking g2 cell | provides: state toggle]  
**Evidence**:  
- Clicking **F** (g2, value 1) toggles it to 0.  
- Clicking **A** (g2, value 1) toggles it to 0.  

### g3
**Rule**: Unconfirmed.  
**Evidence**: No recorded clicks on g3 cells in the trajectory.  
**Application**: The rule for g3 cannot be determined from the provided data. It may involve toggling the cell or affecting adjacent cells, but this requires further observation.  

## Application Procedure
1. **For g1 or g2**: Use [reuse skill: toggle-cell-state] to toggle the cell's state.  
   - Example: Clicking **G** (g1) changes it from 0 to 1.  
2. **For g3**: No rule can be inferred. Further experiments are needed.  

## Uncertainties
- The rule for g3 remains untested.  
- The problem statement mentions that glyph-specific rules may differ based on the cell's value (0/1), but this is not observed in the given trajectory.
