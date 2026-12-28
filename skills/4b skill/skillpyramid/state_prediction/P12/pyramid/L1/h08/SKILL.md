---
name: state-prediction-p12-h08
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3, using foundational cell-flip operation
---

# State-Transition Rules for Glyphs g1, g2, g3

## Purpose
Implements glyph-specific state transitions by delegating universal cell-flip operation to a base skill, with variations in neighbor effects handled by glyph-specific rules.

## When to Use
- When applying state transitions for glyphs g1, g2, or g3
- As a composite skill combining base cell-flip operation with glyph-specific neighbor rules

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)
- Neighbor cells' original states

## Workflow
1. Identify the clicked cell's glyph and state
2. [reuse skill: cell-flip-base | when: click | provides: flip]
3. Apply glyph-specific neighbor rules independently
   - For g1: (clicked=1, neighbor=1) → 1; (clicked=0, neighbor=1) → 0
   - For g2: (clicked=0, neighbor=1) → 0; (clicked=1, neighbor=1) → 1
   - For g3: (clicked=1, neighbor=1) → 1; (clicked=0, neighbor=1) → 0

## Verification
- Confirm clicked cell's value has toggled (0 ↔ 1)
- Verify neighbor states match glyph-specific rules
- Ensure boundary conditions are respected

## Constraints / Guardrails
- Base cell-flip operation handles universal cell toggling
- Glyph-specific rules handle neighbor effects (g1: right/down, g2: up/left, g3: left/down)
- Out-of-bounds neighbors are ignored
- Uncertain neighbor rules remain unimplemented

## Output
- Clicked cell's value flipped (0 ↔ 1)
- Neighbor states updated according to glyph-specific rules
- Original board state preserved for simultaneous updates
