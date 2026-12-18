---
name: state-prediction-p08-h01
description: |
  Skill for P08: Button Click Transition Rules with reused toggle operation
---

# Skill for P08: Button Click Transition Rules

## Purpose
Applies glyph-specific transition rules for button clicks, delegating the core cell toggle operation to a reusable skill.

## When to Use
- When a button is clicked and the task requires applying glyph-specific transition rules
- As a composite skill combining base operations with glyph-specific logic

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click
- The glyph-specific rule table for neighbor interactions

## Workflow
1. [reuse skill: toggle-cell-value | when: cell click detected | provides: value flip]
2. For **g1** cells:  
   - Clicking a `g1` cell flips its value (0 ↔ 1). Neighbors remain unchanged.  
   - **Evidence**: Confirmed through multiple observed transitions (steps 2, 5, 6, 7).
3. For **g2** cells:  
   - Clicking a `g2` cell flips its value (0 ↔ 1). Neighbors remain unchanged.  
   - **Evidence**: Confirmed through transitions (steps 1, 3, 4).
4. For **g3** cells:  
   - Clicking a `g3` cell flips its value (0 ↔ 1). Neighbors remain unchanged.  
   - **Note**: This follows the pattern of `g1`/`g2` but requires further validation.

## Verification
- Confirm the clicked cell's value has changed
- Ensure neighboring cells remain unaffected
- Validate glyph-specific rules match observed transitions

## Constraints / Guardrails
- Only affects the clicked cell
- Does not modify neighboring cells
- Applies regardless of glyph type
- Respects board boundaries (no changes for out-of-bounds neighbors)
- Glyph-specific rules must be explicitly defined for each glyph

## Output
- The updated board state with the clicked cell's value flipped and glyph-specific rules applied
