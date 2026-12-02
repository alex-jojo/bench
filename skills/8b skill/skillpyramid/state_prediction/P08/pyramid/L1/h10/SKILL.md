---
name: state-prediction-p08-h10
description: |
  Skill for Transition Rules in Glyph-Based Clicking using shared toggle operation
---

# Skill for Transition Rules in Glyph-Based Clicking

## Purpose
Apply glyph-specific transition rules by delegating the core toggle operation to a shared skill.

## When to Use
- When a cell is clicked and its value needs to be inverted based on its glyph
- As part of glyph-specific transition rules in a 3x3 grid

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. Identify the glyph of the clicked cell (g1, g2, or g3)
2. [reuse skill: toggle-cell-value | when: glyph is identified | provides: toggle value]
3. Ignore neighboring cells unless additional data confirms otherwise

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no other cells were modified
- Validate that the glyph type was correctly identified

## Constraints / Guardrails
- Does not affect neighboring cells (per observed trajectory data)
- Clips at board boundaries (no action taken for out-of-bounds cells)
- Does not trigger chained clicks
- Glyph type is used only for contextual identification, not for modifying behavior

## Output
The clicked cell's value is inverted (0 ↔ 1) according to its glyph type
