---
name: state-prediction-p10-h08
description: |
  Skill for P10: Glyph Transition Rules with Toggle Reuse
---

# Skill for P10: Glyph Transition Rules with Toggle Reuse

## Purpose
Applies glyph-specific transition rules using a reusable toggle operation for clicked cells, with boundary-aware neighbor handling.

## When to Use
- When resolving state transitions for P10 grid cells based on glyph type
- As a specialized skill that delegates core toggle logic to a shared atomic skill

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click
- Neighbor cell identifiers for boundary checks

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, g3).  
2. **Check Value**: Note the clicked cell's value (0 or 1) before the click.  
3. **Apply Base Toggle**:  
   [reuse skill: toggle-clicked-cell | when: glyph is g1 or g2 | provides: core toggle operation]  
   - For **g1/g2**: Execute the toggle operation from the shared skill.  
4. **Handle g3 Special Case**:  
   [reuse skill: toggle-clicked-cell | when: glyph is g3 | provides: core toggle operation]  
   - If glyph is **g3**:  
     - Execute the toggle operation from the shared skill.  
     - If original value was **0**:  
       - Toggle the left neighbor (if it exists).  
       - For boundary cells (e.g., I), skip non-existent neighbors.  
     - If original value was **1**:  
       - No additional neighbor changes.  
5. **Boundary Handling**: For edge cells (e.g., I), ignore non-existent neighbors.  

## Verification
- Confirm the clicked cell's value has been toggled.  
- For g3: Verify left neighbor toggle only occurs when original value was 0.  
- Ensure no unintended modifications to other cells.  

## Constraints / Guardrails
- Only the clicked cell and its left neighbor (for g3) may change.  
- Boundary cells must not attempt to modify non-existent neighbors.  
- Glyph-specific rules take precedence over general toggle logic.  

## Output
The updated board state with applied glyph-specific transitions.
