---
name: state-prediction-p05-h19
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with g2 Toggle Reuse
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply transition rules for glyphs g1, g2, and g3, with g2 toggling delegated to a reusable atomic skill.

## When to Use
- Clicking a cell with glyph g1, g2, or g3.
- Requires knowledge of the clicked cell's state (0 or 1) before the click.

## Inputs / Expected Context
- The clicked cell's identifier (A-I) and its state (0 or 1) prior to the click.
- The board's current state for boundary and neighbor checks.

## Workflow
1. **Identify the glyph** of the clicked cell.  
2. **Check the state** (0 or 1) of the clicked cell **before** the click.  
3. **Apply the rule** based on the glyph and state:  
   - For **g1**:  
     - 0 → Toggle itself and two rows down (if exists).  
     - 1 → Toggle itself, directly down, and directly right (if exists).  
   - For **g2**:  
     - [reuse skill: state-prediction-p05-g2-toggle | when: g2 cell clicked | provides: toggle g2 regardless of state]  
   - For **g3**:  
     - 1 → Toggle itself.  

### Notes:
- **Boundary conditions** (e.g., edges of the grid) may reduce the number of affected cells.  
- **Untested cases** (e.g., g2 when 1, g3 when 0) require further observation.  

## Verification
- Confirm the clicked cell's state changes as per its glyph's rule.  
- For g2, verify the cell's state flips without affecting others.  
- For g1/g3, ensure only specified cells are toggled.  

## Constraints / Guardrails
- Only applicable to g1, g2, and g3 glyphs.  
- No effects on neighboring cells or other glyphs (g1, g3) unless explicitly stated.  
- Assumes no chained interactions or delayed effects.  

## Output
- The clicked cell's value is modified according to its glyph's rule.  
- For g2, the cell's state is flipped (0 ↔ 1) regardless of initial state.
