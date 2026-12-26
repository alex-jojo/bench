---
name: state-prediction-p05-h15
description: |
  Skill for Transition Rules of Glyphs g1, g3, and Reused g2 Toggle
---

# Skill for Transition Rules of Glyphs g1, g3, and Reused g2 Toggle

## Purpose
Apply transition rules for glyphs g1, g3, and delegate g2 toggling to a reusable atomic skill.

## When to Use
- Clicking cells with glyphs g1, g3, or g2 (A, C, G) in any state (0 or 1).

## Inputs / Expected Context
- A cell identifier (A-I) and its current state (0 or 1).
- Board configuration with glyphs g1, g3, and g2.

## Workflow
1. **For g1**:
   - If the clicked cell is value `1`, toggle the cell and the cell directly below it (if it exists).
   - If the clicked cell is value `0`, toggle the cell and the cell directly above it (if it exists).
2. **For g3**:
   - Toggle the cell itself if the clicked cell is value `1`. The behavior for value `0` is unknown.
3. **For g2**:
   [reuse skill: state-prediction-p05-g2-toggle | when: clicking a g2 cell | provides: toggle g2 cell state]

## Verification
- Confirm the clicked g1/g3 cell's state changes as per rules.
- Ensure g2 cells are toggled via the shared skill without side effects.

## Constraints / Guardrails
- Only applies to g1, g3, and g2 cells.
- No effects on neighboring cells or other glyphs.
- Assumes no chained interactions or delayed effects.

## Output
- Modified cell states for g1/g3 per rules, and g2 cells toggled via shared skill.
