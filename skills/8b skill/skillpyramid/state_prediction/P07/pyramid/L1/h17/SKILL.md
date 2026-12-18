---
name: state-prediction-p07-h17
description: |
  Skill for P07: Transition Rules for Glyphs g1, g2, g3 with basic-flip reuse
---

# Skill for P07: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply transition rules for glyphs g1, g2, g3 using atomic flip operations and neighbor interactions. Delegates cell flipping to state-prediction-p07-basic-flip.

## When to Use
- Clicking a button with glyph g1, g2, or g3
- Applying transition rules based on clicked cell value and glyph type
- Reusing atomic flip operation for consistent cell toggling

## Inputs / Expected Context
- Button glyph (g1, g2, or g3)
- Current cell value (0 or 1)
- Board state (for neighbor verification)

## Workflow
1. **Identify Glyph**: Confirm the clicked button's glyph (g1, g2, or g3)
2. **Check Value**: Read original value (0 or 1) of clicked cell
3. **Apply Rule**:
   - **For g1**:
     - If value is 1: [reuse skill: state-prediction-p07-basic-flip | when: glyph is g1 | provides: cell flip] and toggle down neighbor
     - If value is 0: [reuse skill: state-prediction-p07-basic-flip | when: glyph is g1 | provides: cell flip] only
   - **For g2**:
     - [reuse skill: state-prediction-p07-basic-flip | when: glyph is g2 | provides: cell flip]
   - **For g3**:
     - If value is 1: [reuse skill: state-prediction-p07-basic-flip | when: glyph is g3 | provides: cell flip] and toggle left neighbor
     - If value is 0: [reuse skill: state-prediction-p07-basic-flip | when: glyph is g3 | provides: cell flip] and toggle right neighbor
4. **Clip Boundaries**: Ignore neighbors outside grid
5. **Simultaneous Update**: Apply changes using original board state

## Verification
- Confirm cell flip via basic-flip skill
- Validate neighbor toggling per glyph rules
- Ensure boundary clipping behavior

## Constraints / Guardrails
- Only applies to g1, g2, g3 glyphs
- Neighbor toggling follows glyph-specific rules
- Requires explicit glyph confirmation before application

## Output
- Updated board state with flipped cell and neighbor toggles (if applicable)
- All other cells remain unchanged
