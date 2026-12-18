---
name: state-prediction-p01-h13
description: |
  Skill for P01 with reused toggle operation
---

# Skill for P01

## Glyph Rules

### g1
**Rule**: Clicking a g1 cell toggles it.  
**Evidence**:  
- Clicking A (g1, 0) toggled it to 1 (step 5).  
- Clicking H (g1, 0) toggled it to 1 (step 6).  
- Clicking I (g1, 1) toggled it to 0 (step 2).  
**Application**: [reuse skill: toggle-clicked-cell | when: g1 cell clicked | provides: cell toggle]  

### g2
**Rule**: Clicking a g2 cell toggles it.  
**Evidence**:  
- Clicking E (g2, 0) toggled it to 1 (step 1).  
**Application**: [reuse skill: toggle-clicked-cell | when: g2 cell clicked | provides: cell toggle]  

### g3
**Rule**: Clicking a g3 cell toggles it.  
**Evidence**:  
- Clicking B (g3, 0) toggled it to 1 (step 3).  
- Clicking D (g3, 1) toggled it to 0 (step 7).  
**Application**: [reuse skill: toggle-clicked-cell | when: g3 cell clicked | provides: cell toggle]  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell.  
2. **Trigger Toggle**: Use the shared toggle operation for all glyphs.  
3. **No Neighbor Changes**: Leave all other cells unchanged.  

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1) via the shared toggle operation  
- Ensure no other cells have been modified  

## Constraints / Guardrails
- **No neighbor interactions**: Only the clicked cell is affected  
- **Boundary handling**: Cells at edges have no additional constraints  
- **No chaining**: Changes are applied simultaneously using the original state  
- **Glyph neutrality**: The toggle operation is glyph-agnostic and reused across all glyph rules  

## Output
- The clicked cell's value is flipped (0 ↔ 1) using the shared toggle operation  
- All other cells remain unchanged
