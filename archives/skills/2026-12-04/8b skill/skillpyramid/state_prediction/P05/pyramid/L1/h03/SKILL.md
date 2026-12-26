---
name: state-prediction-p05-h03
description: |
  Skill for Transition Rules of Glyphs g1, g2, and g3 with g2 toggling delegated to a reusable component
---

# Skill for Transition Rules of Glyphs g1, g2, and g3

## Purpose
Apply transition rules for glyphs g1, g2, and g3, with g2 toggling handled via a reusable skill.

## When to Use
- When resolving state transitions for glyphs g1, g2, and g3 in a 3x3 grid.
- Specifically for g2 toggling operations (A, C, G).

## Inputs / Expected Context
- A cell identifier (A-I) and its current state (0 or 1).
- The task's boundary constraints (e.g., edge cells).

## Workflow
1. **Glyph g1**: [reuse skill: state-prediction-p05-g2-toggle | when: g1 cell clicked | provides: toggle operation]  
   *Note: g1 rules remain unresolved; no action is taken.*  

2. **Glyph g2**:  
   [reuse skill: state-prediction-p05-g2-toggle | when: g2 cell clicked | provides: toggle operation]  
   *This handles toggling of g2 cells (A, C, G) regardless of their state.*  

3. **Glyph g3**:  
   - Check the state of the clicked g3 cell (0 or 1).  
   - If the cell is **0**, toggle itself and the cell to its right.  
   - If the cell is **1**, toggle itself.  
   - Apply changes simultaneously using the original board state.  

## Verification
- Confirm g2 toggling is handled by the referenced skill (no manual implementation).  
- Validate g3 transitions follow the specified rules.  
- Ensure no unintended modifications to other glyphs or boundary cells.  

## Constraints / Guardrails
- **Glyph g1**: No rules defined; no action is taken.  
- **Glyph g2**: Only applicable to cells A, C, G. No effects on neighbors or other glyphs.  
- **Glyph g3**: Boundary cells (e.g., rightmost column) must follow edge-case rules.  
- No chained interactions or delayed effects.  

## Output
- g2 cells (A, C, G) toggled via reusable skill.  
- g3 cells modified according to their state (0 → toggle self and right cell; 1 → toggle self).  
- g1 cells left unchanged due to unresolved rules.
