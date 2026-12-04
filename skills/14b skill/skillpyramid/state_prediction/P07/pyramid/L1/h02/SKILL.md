---
name: state-prediction-p07-h02
description: |
  Skill for Instance P07
---

# Instance P07 - Cell Toggle Rules

## Purpose
Define glyph-specific cell toggle behavior for Instance P07, delegating self-toggle operations to the shared `cell-self-toggle` atomic skill.

## When to Use
When executing clicks on cells with glyphs g1, g2, or g3 in Instance P07, following the observed rules for value transitions.

## Inputs / Expected Context
- Current board state (A-I values)
- Clicked cell identifier (A-I)
- Glyph type of the clicked cell (g1, g2, or g3)

## Workflow
### Glyph g1
[reuse skill: cell-self-toggle | when: g1 cell clicked | provides: toggle clicked cell's value (0↔1) without affecting neighbors]

### Glyph g2
[reuse skill: cell-self-toggle | when: g2 cell clicked | provides: toggle clicked cell's value (0↔1) without affecting neighbors]

### Glyph g3
No evidence exists to determine transition rules for g3 cells in this instance. Requires additional observations.

## Verification
- For g1/g2: Confirm only the clicked cell's value changed, with no neighbor modifications (ensured by `cell-self-toggle`).
- For g3: No verification possible due to lack of observed behavior.

## Constraints / Guardrails
- Does not handle g3 cell behavior
- Relies on `cell-self-toggle` for g1/g2 operations (which guarantees no neighbor effects)
- Applies rules simultaneously using original board state

## Output
- For g1/g2: Clicked cell value flipped (0↔1) via `cell-self-toggle`
- For g3: No defined output (behavior unresolved)
