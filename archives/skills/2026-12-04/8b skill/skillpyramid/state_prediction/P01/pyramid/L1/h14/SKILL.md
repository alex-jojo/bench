---
name: state-prediction-p01-h14
description: |
  Skill for Transition Rules in Glyph-Based Clicks with Reused Toggle Operation
---

# Skill for Transition Rules in Glyph-Based Clicks

## Purpose
Apply glyph-specific transition rules for cell clicks using a shared toggle operation for core cell inversion.

## When to Use
When handling clicks on cells with glyphs g1, g2, or g3, applying state transitions based on their defined rules.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current state (0 or 1)
- The original board state for simultaneous updates

## Workflow
1. **Identify the glyph** of the clicked cell (A-H-I).  
2. **Check the cell's state** (0 or 1) before the click.  
3. **Apply the glyph-specific rule:**  
   - **g1/g3:**  
     [reuse skill: cell-toggle-rule | when: g1/g3 click | provides: cell inversion without neighbors]  
     Toggle the clicked g1/g3 cell regardless of its state.  
   - **g2:**  
     Toggle the clicked g2 cell and its adjacent cells (up, down, left, right).  
4. **Simultaneously apply changes** using the original board state.  
5. **Clip boundaries:** No changes for out-of-bounds cells.  

## Verification
- Confirm g1/g3 cells flip state (0 ↔ 1) with no neighbor changes.  
- Validate g2 cells toggle themselves and adjacent cells as specified.  

## Constraints / Guardrails
- **Glyph specificity:** Rules are tied to glyph types (g1/g2/g3).  
- **Boundary behavior:** Out-of-bounds cells are unchanged.  
- **State independence:** Toggles apply regardless of initial value (0 or 1).  

## Output
- g1/g3 cells: Inverted state (0 ↔ 1) with no neighbor effects.  
- g2 cells: Inverted state and adjacent cells (up, down, left, right).
