---
name: state-prediction-p12-h04
description: |
  Skill for Instance P12 with reusable cell-flip operation
---

# Skill for Instance P12

## Purpose
Apply glyph-specific neighbor rules after toggling the clicked cell's value using a shared atomic operation.

## When to Use
For tasks involving Instance P12 where specific neighbor updates depend on the clicked cell's glyph and pre-click state.

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Clicked cell's glyph (g1, g2, or g3)
- Original value of the clicked cell (0 or 1)

## Workflow
1. Identify the clicked cell's glyph and original value.
2. [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]
3. Apply glyph-specific neighbor rules based on the original value:
   - **g2**: If original value was 1, flip the up neighbor (if exists).
   - **g1**: If original value was 0, flip right and down neighbors (if exist).
   - **g3**: No neighbor changes.
4. Clip changes at board boundaries.
5. Update all affected cells simultaneously using the original board state.

## Verification
Confirm the clicked cell's value is toggled via the shared operation and verify neighbor updates match the glyph-specific rules using the original board state.

## Constraints / Guardrails
- Neighbor updates depend only on the original clicked value and glyph.
- No chained reactions or additional clicks are triggered.
- g1's behavior for clicked value 1 is untested.
- g3's behavior for clicked value 1 is untested.

## Output
Updated board state reflecting toggled cell and glyph-specific neighbor changes.
