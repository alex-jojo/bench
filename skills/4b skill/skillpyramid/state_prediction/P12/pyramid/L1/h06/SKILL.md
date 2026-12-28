---
name: state-prediction-p12-h06
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with cell-flip base reuse
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Defines state transitions for glyphs g1, g2, and g3, leveraging a reusable cell-flip base operation for core toggling logic.

## When to Use
- When applying glyph-specific state transitions
- As a foundation for glyph-specific neighbor effects

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)
- Neighbor states (0 or 1) for boundary conditions

## Workflow
1. [reuse skill: cell-flip-base | when: clicked cell | provides: flipped clicked cell] - Toggle clicked cell's value (0 ↔ 1)
2. Apply glyph-specific neighbor rules:
   - g1: Update right and down neighbors using neighbor_table
   - g2: No neighbor changes
   - g3: No neighbor changes
3. Boundary neighbors are ignored if out-of-bounds

## Verification
- Confirm clicked cell's value has toggled (0 ↔ 1)
- Verify neighbor states match expected transformations per glyph
- Ensure boundary neighbors are not modified

## Constraints / Guardrails
- Cell-flip-base handles core toggling logic
- Glyph-specific rules define neighbor effects
- Boundary conditions (out-of-bounds neighbors) are ignored
- No chained clicks or intermediate rewards

## Output
- Clicked cell's value flipped (0 ↔ 1)
- Neighbor states updated according to glyph-specific rules
- Boundary neighbors remain unchanged
