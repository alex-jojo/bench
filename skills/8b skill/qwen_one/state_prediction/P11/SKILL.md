

# Reusable Skill for Board State Transition Rules

## Glyph-Specific Transition Rules

### **g1**  
**Rule**: Clicking a g1 cell toggles itself only.  
**Evidence**:  
- **Trajectory H02**: Clicking B (g1) when it's 1 toggles B from 1 to 0. No other changes.  
- **Trajectory H03**: Clicking G (g1) when it's 1 toggles G from 1 to 0. No other changes.  
- **Trajectory H13**: Clicking B (g1) when it's 1 toggles B from 1 to 0. No other changes.  

### **g2**  
**Rule**: Clicking a g2 cell toggles itself only.  
**Evidence**:  
- **Trajectory H01**: Clicking E (g2) when it's 0 toggles E from 0 to 1. No other changes.  
- **Trajectory H04**: Clicking E (g2) when it's 1 toggles E from 1 to 0. No other changes.  
- **Trajectory H08**: Clicking D (g2) when it's 0 toggles D from 0 to 1. No other changes.  

### **g3**  
**Rule**: Clicking a g3 cell toggles itself only.  
**Evidence**:  
- **Trajectory H01**: Clicking I (g3) when it's 0 toggles I from 0 to 1. No other changes.  
- **Trajectory H08**: Clicking H (g3) when it's 1 toggles H from 1 to 0. No other changes.  
- **Trajectory H10**: Clicking A (g3) when it's 1 toggles A from 1 to 0. No other changes.  

## Application Procedure

1. **Identify the Glyph**: Determine the glyph of the clicked button (g1, g2, or g3) using the provided tile mappings.  
2. **Check Original Value**: Note the value (0 or 1) of the clicked cell before the click.  
3. **Toggle the Cell**: Flip the clicked cell's value (0 → 1 or 1 → 0).  
4. **No Neighbor Changes**: Do not modify any neighboring cells, as observed in all trajectories.  

## Unresolved Cases

- **Neighbor Effects**: The problem statement suggests that clicking a 0 or 1 may affect neighbors differently, but no examples in the provided trajectories show neighbor changes. This could indicate a limitation in the data or a misinterpretation of the rules.  
- **Boundary Conditions**: The rules do not specify behavior at board edges, but all observed clicks adhered to the "clip at boundaries" rule implicitly.  

## Summary

The inferred rules indicate that clicking any cell toggles itself only, regardless of its glyph or original value. This skill applies universally to all boards in this instance, ensuring predictable state transitions.