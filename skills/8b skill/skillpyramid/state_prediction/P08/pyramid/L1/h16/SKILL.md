---
name: state-prediction-p08-h16
description: |
  Skill: Button Click Transition Rules for Glyphs g1, g2, g3 with reusable toggle operation
---

# Skill: Button Click Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule:** [reuse skill: toggle-cell-value | when: clicking a g1 button | provides: toggle cell value]  
**Evidence:**  
- Clicking E (g1) when it was 1 toggled it to 0, and neighbors D (0), F (1), B (0), H (0) remained unchanged.  
- Clicking I (g1) when it was 0 toggled it to 1, and neighbors H (0), F (1) remained unchanged.  

## Glyph g2
**Rule:** [reuse skill: toggle-cell-value | when: clicking a g2 button | provides: toggle cell value]  
**Evidence:**  
- Clicking C (g2) when it was 0 toggled it to 1, and neighbors B (0), D (0), F (1) remained unchanged.  

## Glyph g3
**Rule:** [reuse skill: toggle-cell-value | when: clicking a g3 button | provides: toggle cell value]  
**Evidence:**  
- Clicking H (g3) when it was 1 toggled it to 0, and neighbors G (1), I (0), E (1) remained unchanged.  
- Clicking A (g3) when it was 1 toggled it to 0, and neighbors B (0), D (0) remained unchanged.  

## Application Procedure
1. **Identify the glyph** of the clicked button (g1, g2, or g3).  
2. [reuse skill: toggle-cell-value | when: clicking a glyph button | provides: toggle cell value]  
3. **Verify** the clicked cell's value has changed while neighbors remain unaffected.  

## Unresolved Cases
- **Boundary Conditions:** The rules assume all neighbors exist. For edge cells (e.g., A, I), neighbors are only those within the grid.  
- **Glyph-Specific Variations:** The trajectory does not provide evidence of differing rules for glyphs. All glyphs follow the same toggle rule.  

**Note:** This skill delegates the core toggle operation to `toggle-cell-value` while retaining glyph-specific evidence and boundary handling.
