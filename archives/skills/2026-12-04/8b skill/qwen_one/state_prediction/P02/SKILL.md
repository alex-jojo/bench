

# Reusable Skill for Transition Rules in Glyph-Based Board Manipulation

## Glyph Transition Rules

### g1 (Buttons: A, H)
- **Rule**: Clicking a g1 cell toggles its state (0 ↔ 1).  
  - **Evidence**: Trajectory H04 (clicking A, g1) toggled A from 0 to 1. Trajectory H06 (clicking H, g1) toggled H from 1 to 0.  
  - **Boundary Behavior**: No evidence of boundary-specific effects; toggling applies uniformly.  

### g2 (Buttons: C, D, E)
- **Rule**: Clicking a g2 cell toggles its state (0 ↔ 1).  
  - **Evidence**: Trajectory H01 (clicking E, g2) toggled E from 1 to 0. Trajectory H06 (clicking C, g2) toggled C from 1 to 0 and back to 1.  
  - **Boundary Behavior**: No evidence of boundary-specific effects; toggling applies uniformly.  

### g3 (Buttons: B, G, I)
- **Rule**: Clicking a g3 cell toggles its state (0 ↔ 1).  
  - **Evidence**: Trajectory H01 (clicking I, g3) toggled I from 1 to 0. Trajectory H06 (clicking B, g3) toggled B from 0 to 1 and back to 0.  
  - **Boundary Behavior**: No evidence of boundary-specific effects; toggling applies uniformly.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, g3).  
2. **Check Current State**: Read the current value (0 or 1) of the clicked cell.  
3. **Toggle State**: Flip the value of the clicked cell (0 → 1 or 1 → 0).  
4. **Apply Simultaneously**: Ensure all changes are applied based on the original board state before the click.  
5. **Boundary Handling**: No additional rules for boundaries; toggling applies to the clicked cell only.  

## Unresolved Cases
- **Neighboring Cells**: The problem statement mentions that clicking a 0 or 1 might affect neighboring cells differently, but no evidence in trajectories confirms this. All observed transitions only toggle the clicked cell.  
- **Glyph-Specific Rules**: While glyphs share rules, no distinct patterns (e.g., toggling neighbors) were observed.  

This skill applies to any board configuration with the same glyph distribution and transition logic.