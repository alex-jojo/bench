---
name: state-prediction-p05-h04
description: |
  Applies glyph-specific state transitions for g1, g2, and g3 using shared rules for consistency and efficiency.
---

# State-Prediction for P05-H04

## Purpose
Applies glyph-specific state transitions for g1, g2, and g3, leveraging shared rules for consistency and efficiency.

## When to Use
- When resolving state changes for cells with glyphs g1, g2, or g3.
- For tasks requiring standardized cell flip and neighbor effect logic.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, or g3).
- The original value of the clicked cell (0 or 1).
- The original state of neighboring cells (if applicable).

## Workflow
1. [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1, g2, or g3 | provides: core state transition logic]

## Verification
- Confirm cell flips (0↔1) match expected values.
- Verify neighbor changes follow glyph-specific rules (down/right neighbors).
- Ensure no boundary violations or unintended side effects.

## Constraints / Guardrails
- Clip at board boundaries for neighbor checks.
- Only apply neighbor changes if the neighbor exists.
- Rules based on observed patterns in the trajectory; untested cases require refinement.

## Output
Updated state of clicked cell and affected neighbors after applying glyph-specific rules.
