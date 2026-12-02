---
name: state-prediction-p05-h09
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with g2-toggle reuse
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply transition rules for glyphs g1, g2, and g3, with g2 toggling delegated to a shared atomic skill.

## When to Use
- Clicking cells with glyphs g1, g2, or g3.
- Requires knowledge of the clicked cell's glyph and state.

## Inputs / Expected Context
- Clicked cell identifier (A-I) and its current state (0 or 1).
- Board state for simultaneous updates.

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's state** (0 or 1) before the click.  
3. **Apply the rule**:  
   - For **g1**:  
     - If cell is **1**, toggle itself.  
     - If cell is **0**, toggle itself and **one adjacent cell** (e.g., below or right).  
   - For **g2**:  
     [reuse skill: state-prediction-p05-g2-toggle | when: g2 cell clicked | provides: state toggle]  
   - For **g3**:  
     - If cell is **1**, toggle itself and **one adjacent cell** (e.g., below or right).  
     - If cell is **0**, toggle itself and **one adjacent cell**.  
4. **Simultaneously apply all changes** using the original board state.  

## Verification
- Confirm the clicked g1/g3 cell's state and adjacent cell updates (if applicable).  
- For g2, verify the cell's state flips via the g2-toggle skill.  
- Ensure no other cells were modified.

## Constraints / Guardrails
- Only applicable to g1, g2, g3 glyphs.  
- Adjacent cell selection for g1/g3 depends on position; edge cases may vary.  
- No effects on non-target glyphs or cells outside the board.  

## Output
- Updated board state with applied transitions.
