---
name: state-prediction-p11-h08
description: |
  Skill for Instance P11 with reused cell-toggle-self operation
---

# Skill for Instance P11

## Purpose
Provide rules for glyph interactions on a 3x3 board, reusing a shared cell-toggle capability for self-flips.

## When to Use
When executing observed transitions for Instance P11's board state, particularly for glyphs g2 and g3.

## Inputs / Expected Context
- A 3x3 board with cells labeled 0 or 1
- Clicked cell identified by position (A-I)
- Original board state for simultaneous updates
- Rules for neighbor interactions (specific to g3)

## Workflow
### Glyph g2
1. [reuse skill: cell-toggle-self | when: clicked cell is g2 | provides: self-toggle]
2. Leave all other cells unchanged

### Glyph g3
1. If the clicked g3 cell is 1:
   a. [reuse skill: cell-toggle-self | when: g3 is 1 | provides: self-toggle]
   b. Flip the right neighbor cell (if within bounds)
2. If the clicked g3 cell is 0: No action (insufficient evidence)

## Verification
- For g2: Confirm only the clicked cell toggles (0↔1), no other changes
- For g3: When g3 is 1, verify both self-toggle and right-neighbor flip (if applicable)

## Constraints / Guardrails
- g3's right-neighbor flip only occurs when the cell is 1
- g1 behavior remains undefined due to lack of observations
- All changes apply simultaneously using original board state values

## Output
Board state with:
- g2 cells toggled independently
- g3 cells toggled (and right neighbor) when value is 1
- g1 cells unchanged (behavior undefined)
