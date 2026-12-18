---
name: state-prediction-p11-h05
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with reused toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules based on the clicked cell's value, using the core toggle-clicked-cell operation as the base mechanism.

## When to Use
- When handling state transitions for glyphs g1, g2, g3 in the P11 instance
- As part of the broader state prediction workflow

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes
- The original toggle-clicked-cell skill for base operation

## Workflow
1. **Identify the glyph** of the clicked cell
2. **Check its current value** (0 or 1)
3. **Apply the rule** based on the glyph and value:
   - **g1**: 
     - Flip itself (via [reuse skill: toggle-clicked-cell | when: clicked | provides: toggle])
     - If value is 0, flip the right neighbor (if exists)
     - If value is 1, flip the left neighbor (if exists)
   - **g2**: 
     - Flip itself (via [reuse skill: toggle-clicked-cell | when: clicked | provides: toggle])
   - **g3**: 
     - Flip itself (via [reuse skill: toggle-clicked-cell | when: clicked | provides: toggle])
     - If value is 0, flip the right neighbor (if exists)
     - If value is 1, flip the left neighbor (if exists)
4. **Clip at boundaries** and apply changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has flipped
- Ensure neighboring cells are modified according to glyph-specific rules
- Validate that no unintended changes occur outside defined rules

## Constraints / Guardrails
- No neighbor interactions are allowed beyond defined rules
- Must use the original board state for all updates
- Applies only to glyphs g1, g2, g3 as specified

## Output
- The clicked cell's value is flipped (0↔1)
- Neighboring cells are modified according to glyph-specific rules
- All other cells remain unchanged
