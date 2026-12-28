---
name: state-prediction-p05-h11
description: |
  Higher-level skill that delegates to core state-transition rules for glyph-specific state transitions.
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Coordinates glyph-specific state transitions by delegating to the core rules for g1, g2, and g3. Applies standardized logic for cell flips and neighbor modifications based on glyph type and clicked cell value.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked.
- To implement state transitions for all three glyph types through delegation.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, or g3).
- The original value of the clicked cell (0 or 1).
- The original state of neighboring cells (if applicable).

## Workflow
[reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1, g2, or g3 | provides: state-transition rules for glyphs g1, g2, and g3]

## Verification
- Confirm cell flips (0↔1) match expected values.
- Verify neighbor changes follow glyph-specific rules (down/right neighbors).
- Ensure no boundary violations or unintended side effects.

## Constraints / Guardrails
- Clip at board boundaries for neighbor checks.
- Only apply neighbor changes if the neighbor exists.
- Rules are based on observed patterns in the trajectory; untested cases may require further refinement.
- Do not chain clicks or modify cells beyond the defined rules.

## Output
Updated state of clicked cell and affected neighbors after applying glyph-specific rules.
