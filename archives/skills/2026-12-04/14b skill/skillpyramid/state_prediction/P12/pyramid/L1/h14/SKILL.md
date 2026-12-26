---
name: state-prediction-p12-h14
description: |
  Skill for Instance P12
---

# State Prediction for Instance P12

## Purpose
Predict and apply state transitions for specific glyphs (g1, g3) based on cell clicks and neighbor interactions

## When to Use
When executing a click on a cell with a known glyph type (g1 or g3) and value 1, to determine which cells to toggle

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Identification of the clicked cell's position and glyph type
- Knowledge of the glyph-specific rules for neighbor modification

## Workflow
1. Check the value of the clicked cell before the click:
   - If the value is **1**, proceed with the glyph-specific toggle rules
   - If the value is **0**, no changes are applied (no toggling occurs)
2. For **g1** cells:
   - [reuse skill: cell-toggle | when: cell is clicked | provides: toggle clicked cell's value (0 ↔ 1)]
   - Toggle the **cell directly below** (if within bounds) using the original board state
3. For **g3** cells:
   - [reuse skill: cell-toggle | when: cell is clicked | provides: toggle clicked cell's value (0 ↔ 1)]
   - Toggle the **cell to the left** (if within bounds) using the original board state
4. Apply all changes simultaneously using the original board state
5. Clip changes at board boundaries (no out-of-bounds modifications)

## Verification
- Confirm the clicked cell's value was toggled (if original value was 1)
- Verify neighbor cells were toggled according to glyph-specific rules
- Ensure no unintended cells were modified

## Constraints / Guardrails
- Only cells explicitly defined by the rules are modified
- Changes are applied simultaneously using the original board state
- No chained clicks or recursive state updates
- g2 cells have no defined behavior and should be ignored

## Output
- Updated board state with toggled cells according to the rules
- No changes if the clicked cell had value 0
