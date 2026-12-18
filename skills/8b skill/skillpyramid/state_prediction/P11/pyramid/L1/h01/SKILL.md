---
name: state-prediction-p11-h01
description: |
  Skill: Toggle Rule for Glyphs g1, g2, g3 with reused atomic operation
---

# Skill: Toggle Rule for Glyphs g1, g2, g3

## Purpose
Applies the core toggle operation to glyph-specific cells using a reusable atomic skill for value flipping.

## When to Use
- When handling glyph-specific toggle rules (g1/g2/g3)
- As a layered skill that delegates the base toggle operation

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes
- [reuse skill: toggle-clicked-cell | when: toggle operation | provides: 0↔1 flip]

## Workflow
1. Identify the clicked cell's original value (0 or 1)
2. Record the glyph type (g1/g2/g3) for rule application
3. Leave all neighboring cells unchanged
4. Apply the change simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has flipped (0↔1)
- Ensure no neighboring cells have been modified
- Verify the glyph-specific rule is applied correctly

## Constraints / Guardrails
- No neighbor interactions are allowed
- Must use the original board state for all updates
- Applies to all glyphs (g1, g2, g3) through atomic operation reuse
- Cannot modify the referenced toggle-clicked-cell skill

## Output
- The clicked cell's value is flipped (0↔1)
- All other cells remain unchanged
- Glyph-specific rule application is recorded
