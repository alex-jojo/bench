---
name: state-prediction-p01-h02
description: |
  Skill for P01 Instance with reused toggle operation
---

# Skill for P01 Instance

## Glyph Transition Rules

### g1 Rule
**Rule**: Clicking a g1 cell flips its value.  
**Supporting Evidence**:  
- Clicking H (g1) changed H from 1 to 0 (Trajectory H02, Step 1).  
- Clicking A (g1) changed A from 0 to 1 (Trajectory H02, Step 2).  
- Clicking A (g1) again changed A from 1 to 0 (Trajectory H02, Step 6).  
**Application**: [reuse skill: toggle-clicked-cell | when: g1 click | provides: cell toggle]  

### g2 Rule
**Rule**: Clicking a g2 cell flips its value.  
**Supporting Evidence**:  
- Clicking F (g2) changed F from 0 to 1 (Trajectory H02, Step 5).  
- Clicking G (g2) changed G from 0 to 1 (Trajectory H02, Step 7).  
**Application**: [reuse skill: toggle-clicked-cell | when: g2 click | provides: cell toggle]  

### g3 Rule
**Rule**: Clicking a g3 cell flips its value and the value of its left neighbor (if it exists).  
**Supporting Evidence**:  
- Clicking B (g3) changed B from 0 to 1 and A from 0 to 1 (Trajectory H02, Step 3).  
- Clicking D (g3) changed D from 1 to 0 (no left neighbor, so only D flipped) (Trajectory H02, Step 4).  
**Application**: [reuse skill: toggle-clicked-cell | when: g3 click | provides: cell toggle] and toggle left neighbor (if exists)

## Unresolved Cases
- **Boundary Cases for g3**: If a g3 cell is on the leftmost column (e.g., D), only the cell flips. This is explicitly handled by the rule.  
- **Neighbor Interactions**: The rules assume no chaining or additional neighbor interactions beyond the specified stencils.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Apply Rule**:  
   - For **g1** or **g2**, [reuse skill: toggle-clicked-cell | when: g1/g2 click | provides: cell toggle].  
   - For **g3**, [reuse skill: toggle-clicked-cell | when: g3 click | provides: cell toggle] and toggle its left neighbor (if it exists).  
3. **Simultaneous Updates**: Apply all changes using the original board state before the click.  
4. **Boundary Handling**: Clip at board boundaries (e.g., no left neighbor for column 1).  

## Verification
- Confirm the clicked cell's value has flipped (via toggle-clicked-cell)  
- Ensure no other cells have changed unless modified by g3 rules  

## Constraints / Guardrails
- **No neighbor interactions**: Only the clicked cell is toggled by default  
- **Boundary handling**: Cells at edges have no additional constraints  
- **Glyph specificity**: g3's neighbor rules are handled in separate logic  

## Output
- The clicked cell's value is flipped (0↔1) via toggle-clicked-cell  
- All other cells remain unchanged unless modified by g3 rules
