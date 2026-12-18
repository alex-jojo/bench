---
name: state-prediction-p01-h10
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, and g3 with base toggle operation
---

# Skill: Board Transition Rules for Glyphs g1, g2, and g3

## Purpose
Defines transition rules for glyphs g1, g2, and g3, using a base toggle operation for g1/g2 and extended logic for g3.

## When to Use
- When applying transition rules to a 3x3 board with glyphs g1, g2, and g3
- After initializing the board state and identifying the clicked cell

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1, g2, or g3)
- The original board state for simultaneous updates

## Workflow
1. **Base Toggle Operation**  
   [reuse skill: toggle-clicked-cell | when: g1/g2 clicked | provides: 0↔1 flip]  
   - Apply the base toggle to g1/g2 cells using the referenced skill

2. **Glyph-Specific Rules**  
   - **g3**: Toggle clicked cell and left neighbor if clicked cell was 1  
     - Example: Clicking **B** (g3, 1) → B becomes 0 and **A** (left) becomes 0  
     - Note: Conflicting evidence exists for edge cases (e.g., **D** click)  

3. **Simultaneous Update**  
   - Apply all changes using the original board state  
   - Preserve boundary constraints and avoid chained effects  

## Verification
- Confirm base toggle works for g1/g2 via [reuse skill: toggle-clicked-cell]  
- Validate g3 behavior matches documented examples (e.g., **B** click)  
- Ensure no unintended neighbor interactions beyond specified rules  

## Constraints / Guardrails
- **No neighbor interactions**: Base toggle only affects clicked cell  
- **Boundary handling**: Left neighbor for g3 is clipped at column 1  
- **Glyph specificity**: g3's extended logic must be applied after base toggle  

## Output
- Updated board state with:  
  - Flipped g1/g2 cells via [reuse skill: toggle-clicked-cell]  
  - g3-specific changes (self + left neighbor toggle on 1-click)  
  - All other cells unchanged
