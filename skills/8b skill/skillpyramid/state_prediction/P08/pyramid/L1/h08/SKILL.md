---
name: state-prediction-p08-h08
description: |
  Skill for P08 with reuse of toggle-cell-value
---

# Skill for P08

## Purpose
Applies glyph-specific transition rules by reusing the foundational toggle-cell-value operation for cell value flipping.

## When to Use
- When a button is clicked and the task requires applying glyph-specific transition rules
- As a specialized skill for P08 that delegates core toggle operations to a shared skill

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click
- The specific glyph rule to apply (g1, g2, or g3)

## Workflow
1. [reuse skill: toggle-cell-value | when: clicking g1 cell | provides: cell toggle]
2. [reuse skill: toggle-cell-value | when: clicking g2 cell | provides: cell toggle]
3. [reuse skill: toggle-cell-value | when: clicking g3 cell | provides: cell toggle]
4. Apply the specified glyph rule using the original board state
5. Ensure neighboring cells remain unchanged through the shared toggle operation

## Verification
- Confirm the clicked cell's value has changed according to the glyph rule
- Ensure neighboring cells remain unaffected as per the shared toggle operation
- Validate boundary conditions are respected during the toggle

## Constraints / Guardrails
- Only affects the clicked cell as per the shared toggle operation
- Does not modify neighboring cells
- Applies regardless of glyph type
- Respects board boundaries (no changes for out-of-bounds neighbors)
- Requires explicit glyph rule specification for operation

## Output
- The updated board state with the clicked cell's value flipped according to the glyph rule
