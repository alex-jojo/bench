---
name: state-prediction-p04-h05
description: |
  Toggles button state using shared flip-cell-value operation
---

# Skill: Toggle Button State (Reused)

## Purpose
Delegate cell flipping to canonical `flip-cell-value` skill while maintaining glyph-specific neighbor rules.

## When to Use
When toggling a button's state as part of a larger glyph-specific interaction pattern.

## Inputs / Expected Context
- Clicked cell's glyph type (g1/g2/g3)
- Clicked cell's current value (0 or 1)
- Cell position on the board

## Workflow
1. Identify the clicked cell's glyph type (g1/g2/g3)
2. [reuse skill: flip-cell-value | when: cell toggle | provides: value flip]
3. Apply glyph-specific neighbor rules from original workflow
4. Maintain boundary clipping and simultaneous update rules

## Verification
Confirm cell value toggled while neighbor rules execute as per original specification.

## Constraints / Guardrails
- Depends on `flip-cell-value` for core toggle operation
- Maintains original neighbor interaction patterns
- Applies to all glyph types (g1, g2, g3)

## Output
Toggled cell value with glyph-specific neighbor effects preserved
