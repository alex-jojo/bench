---
name: state-prediction-p11-h10
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base-cell-flip reuse
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Apply glyph-specific state transition rules for board clicks, delegating the base cell flip operation to a reusable skill.

## When to Use  
When a cell is clicked and glyph-specific neighbor rules are applicable.

## Inputs / Expected Context  
- A cell with any glyph (g1, g2, g3).  
- The cell's current value (0 or 1).  
- Neighbor cells and their states.

## Workflow  
1. Identify the glyph of the clicked cell (g1, g2, or g3).  
2. Check its original value (0 or 1).  
3. Determine neighbors based on the stencil (e.g., "right_down" for A).  
4. [reuse skill: base-cell-flip | when: clicking any glyph | provides: flip clicked cell]  
5. Apply glyph-specific neighbor rules:  
   - **For g1**: If clicked is 1 and neighbor is 0, neighbor remains 0.  
   - **For g2**: If clicked is 0 and neighbor is 0, neighbor becomes 1.  
   - **For g3**:  
     - If clicked is 0 and neighbor is 0 → neighbor remains 0.  
     - If clicked is 0 and neighbor is 1 → neighbor becomes 0.  
     - If clicked is 1 and neighbor is 0 → neighbor becomes 1.  

## Verification  
Confirm the clicked cell's value has toggled (0 ↔ 1) and no neighbors have been modified by the base flip. Verify glyph-specific neighbor updates match documented rules.

## Constraints / Guardrails  
- Neighbors are clipped at board boundaries and unchanged if out of bounds.  
- Base-cell-flip handles all uniform cell flips; glyph-specific rules override neighbor behavior.  
- Boundary cells (edges of the board) have no neighbors.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with neighbors updated according to glyph-specific rules.
