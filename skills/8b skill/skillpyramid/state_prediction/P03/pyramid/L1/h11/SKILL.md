---
name: state-prediction-p03-h11
description: |
  Skill for Transition Rules in Instance P03 with reused toggle-cell operation
---

# Transition Rules for Instance P03

## Purpose
Applies glyph-specific transition rules for cell interactions, leveraging the reusable toggle-cell operation for fundamental value flips.

## When to Use
[reuse skill: toggle-cell | when: cell toggle required | provides: basic flip operation]
When handling cell clicks in Instance P03, this skill applies glyph-specific rules after performing a basic toggle via the toggle-cell skill.

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the 3x3 grid

## Workflow
1. **Identify the clicked cell's glyph and value**
2. [reuse skill: toggle-cell | when: cell toggle required | provides: basic flip operation] to flip the clicked cell's value
3. **Apply glyph-specific rules**:
   - **g1**: No additional neighbor interactions
   - **g2**: Toggle the **left neighbor** (if it exists)
   - **g3**: No additional neighbor interactions
4. **Boundary Handling**:
   - Ignore neighbors outside the 3x3 grid
   - Apply all changes simultaneously using the original board state

## Verification
Confirm:
- The clicked cell's value is flipped via toggle-cell
- Glyph-specific neighbor toggles are applied correctly
- All changes use the original board state

## Constraints / Guardrails
- Only affects the clicked cell and its explicitly defined neighbors
- No chained updates or delayed effects
- Neighbors outside the grid are ignored
- Glyph-specific rules override basic toggle behavior

## Output
- The clicked cell's value is flipped (0 ↔ 1)
- Additional neighbor toggles are applied as per glyph rules
