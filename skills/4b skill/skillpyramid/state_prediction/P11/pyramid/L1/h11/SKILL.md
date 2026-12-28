---
name: state-prediction-p11-h11
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base flip reuse
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Implement glyph-specific state transitions by reusing a base cell flip capability, with additional neighbor-based rules for g1, g2, and g3.

## When to Use  
When a cell with glyph `g1`, `g2`, or `g3` is clicked, and neighbor-based rules apply based on the glyph type.

## Inputs / Expected Context  
- A cell with any glyph (g1, g2, g3).  
- The cell's current value (0 or 1).  
- Neighbor cell states for glyph-specific rules.

## Workflow  
1. **Click a cell with glyph `g1`**:  
   [reuse skill: base-cell-flip | when: clicking g1 | provides: flip cell]  
   - Flip the **down** and **left** neighbors if they are `1`.

2. **Click a cell with glyph `g2`**:  
   [reuse skill: base-cell-flip | when: clicking g2 | provides: flip cell]  
   - Flip the **up** and **right** neighbors if they are `1`.

3. **Click a cell with glyph `g3`**:  
   [reuse skill: base-cell-flip | when: clicking g3 | provides: flip cell]  
   - Flip the **up** and **left** neighbors if they are `1`.

## Verification  
Confirm the clicked cell's value has toggled (0 ↔ 1) and verify neighbor flips match glyph-specific rules.

## Constraints / Guardrails  
- Neighbors are only flipped if they are `1` and within board boundaries.  
- Base flip (no neighbors) is handled by the reused skill.  
- Boundary cells (edges of the board) are treated as having no neighbors.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with neighbor cells modified according to glyph-specific rules.
