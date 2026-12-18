---
name: state-prediction-p11-h08
description: |
  Skill for P11: State-Transition Rules for Glyphs g1, g2, and g3 with reusable toggle operation
---

# Skill for P11: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies glyph-specific state transition rules using a reusable toggle operation for clicked cells. Handles g2 and g3 with confirmed behavior, and g1 with unresolved rules.

## When to Use
- When resolving state transitions for P11 board with glyphs g1, g2, and g3
- As a composite skill combining base operations with glyph-specific logic

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes
- Explicit indication of glyph type for rule application

## Workflow
1. **For g2 cells**:  
   [reuse skill: toggle-clicked-cell | when: clicking a g2 cell | provides: toggle]  
   Flip the clicked g2 cell's value (0↔1) without affecting neighbors.  

2. **For g3 cells**:  
   [reuse skill: toggle-clicked-cell | when: clicking a g3 cell | provides: toggle]  
   Flip the clicked g3 cell's value (0↔1) without affecting neighbors.  

3. **For g1 cells**:  
   Apply unresolved rule (no data available to determine behavior).  

4. **Boundary Handling**: Clip at board boundaries for all operations.  
5. **Simultaneous Updates**: Apply all changes using the original board state.  

## Verification
- Confirm g2/g3 cells flip value on click with no neighbor changes  
- Verify g1 behavior matches unresolved rule documentation  
- Ensure boundary clipping is enforced  
- Confirm all updates use original board state  

## Constraints / Guardrails
- Only applies to P11 board layout (3x3 grid)  
- g1 rules require explicit interaction data  
- No neighbor modifications allowed for g2/g3  
- Must use original board state for all updates  

## Output
- g2/g3 cells: Flipped value (0↔1) with no neighbor changes  
- g1 cells: Unresolved behavior as documented  
- Consistent boundary handling and state preservation
