---
name: state-prediction-p02-h01
description: |
  Provisional Skill for Instance P02 with reused glyph state transitions
---

# Provisional Skill for Instance P02

## Purpose
Apply glyph-specific state transitions for the 3x3 board using conditional neighbor effects based on pre-click cell values (0/1). Delegates to [reuse skill: glyph-state-conditional-toggle | when: glyph-specific rules | provides: conditional neighbor effects].

## When to Use
When executing a single click on any cell in the 3x3 grid for instance P02, where the transition rules depend on the clicked cell's glyph and its pre-click value (0/1).

## Inputs / Expected Context
- Current board state (array of 0/1 values for cells A-I)
- Clicked cell identifier (A-I)
- Glyph type of the clicked cell (g1, g2, or g3)
- Original value of the clicked cell (0 or 1)

## Workflow
1. Identify the clicked cell's glyph and original value
2. [reuse skill: glyph-state-conditional-toggle | when: single-cell click | provides: glyph-specific toggle with neighbor effects]
3. Apply the resulting board state from the reused skill
4. Verify that all changes are based on the original board state and boundaries are respected

## Verification
- Confirm the clicked cell toggled correctly (0→1 or 1→0)
- Validate neighbor toggles followed glyph-specific rules:
  - g1: toggled cell below if original value was 1
  - g3: toggled cell right if original value was 1
  - g2: no neighbor toggles
- Ensure boundary clipping prevented out-of-bounds operations
- Note: g3's behavior when original value is 1 remains untested (no evidence in trajectory)

## Constraints / Guardrails
- Only applies to single-click operations
- Does not handle multi-step interactions or chained effects
- g3's behavior when original value is 1 is unknown (no data in trajectory)
- Assumes the reused skill correctly implements glyph-specific rules

## Output
Modified board state with:
- Clicked cell toggled
- Potential neighbor toggles based on original value and glyph rules
- All changes applied simultaneously using original state
