---
name: state-prediction-p01-h11
description: |
  Skill for P01: Transition Rules for Glyphs g1, g2, and g3 with base toggle reuse
---

# Skill for P01: Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies glyph-specific transition rules after toggling the clicked cell using a reusable base operation. Handles g1, g2, and g3 behavior with distinct neighbor effects.

## When to Use
- When applying transition rules for glyphs g1, g2, or g3
- After invoking the base toggle operation for the clicked cell

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1, g2, or g3)
- The original board state for simultaneous updates

## Workflow
1. **[reuse skill: toggle-clicked-cell | when: cell clicked | provides: base toggle]**  
   - Flip clicked cell's value (0↔1) without neighbor effects
2. **Apply glyph-specific rules based on original board state**:  
   - **For g1**:  
     - Flip left neighbor if it exists (tentative rule, no direct examples)  
   - **For g2**:  
     - If original value was 1, flip right neighbor if it exists  
   - **For g3**:  
     - If original value was 1, flip left and right neighbors if they exist  
3. **Update all affected cells simultaneously** using the original board state

## Verification
- Confirm clicked cell's value was flipped by `toggle-clicked-cell`  
- Validate glyph-specific neighbor changes match rules  
- Ensure no unintended side effects from combined operations

## Constraints / Guardrails
- **Base toggle isolation**: Only the clicked cell is modified initially  
- **Neighbor rules**: Applied strictly based on original board state  
- **Boundary handling**: Neighbors outside the board are ignored  
- **Glyph specificity**: g1/g2/g3 rules are distinct and not merged

## Output
- Clicked cell value flipped (0↔1) via base operation  
- Glyph-specific neighbor changes applied as per rules  
- All updates applied simultaneously to the original board state
