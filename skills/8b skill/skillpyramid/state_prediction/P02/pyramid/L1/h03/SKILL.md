---
name: state-prediction-p02-h03
description: |
  Apply glyph-specific transition rules using the atomic `toggle-cell` operation for cell inversion
---

# Skill for P02: Transition Rules for Glyphs g1, g2, and g3

## Purpose
Apply glyph-specific transition rules while reusing the atomic `toggle-cell` operation for cell inversion.

## When to Use
When handling state transitions for glyphs g1, g2, and g3 in the P02 benchmark, using the shared `toggle-cell` skill for base operations.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the 3x3 board
- Glyph type (g1, g2, or g3) determining neighbor interaction rules

## Workflow
1. **Identify Glyph**: Determine the glyph type of the clicked cell.
2. **Base Toggle**: [reuse skill: toggle-cell | when: clicked cell is 0 | provides: base toggle] to invert the clicked cell's value.
3. **Apply Glyph Rules**:
   - **g1**:
     - If clicked as 1: [reuse skill: toggle-cell | when: neighbor is below | provides: toggle neighbor]
   - **g2**:
     - If clicked as 0: [reuse skill: toggle-cell | when: neighbor is below-left | provides: toggle neighbor] + [reuse skill: toggle-cell | when: neighbor is below | provides: toggle neighbor]
   - **g3**:
     - If clicked as 1: [reuse skill: toggle-cell | when: neighbor is right | provides: toggle neighbor]

## Verification
- Confirm the clicked cell's value is inverted.
- Validate neighbor toggles match the glyph-specific rules (e.g., below, below-left, right).

## Constraints / Guardrails
- No boundary-specific behavior beyond clipping at board edges.
- Neighbor interactions are defined by glyph rules, not cell values.
- All changes apply simultaneously using the original board state.

## Output
The clicked cell's value is inverted, and specified neighbors are toggled based on glyph rules. No other cells are modified.
