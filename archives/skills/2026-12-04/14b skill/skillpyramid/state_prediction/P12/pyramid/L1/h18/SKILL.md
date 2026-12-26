---
name: state-prediction-p12-h18
description: |
  Provisional Skill for Instance P12 using shared cell-toggle operation
---

# Provisional Skill for Instance P12

## Purpose
Infer state-transition rules for glyphs **g1**, **g2**, and **g3** based on trajectory H18, leveraging the shared [reuse skill: cell-toggle] for base cell value inversion while applying glyph-specific neighbor modification rules.

## When to Use
When analyzing state transitions for glyphs **g1**, **g2**, and **g3** in the P12 instance, particularly when observing changes from trajectory H18.

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Identification of the clicked cell's position and glyph type
- Observed changes from trajectory H18 (e.g., only clicked cell modified)

## Workflow
1. Identify the glyph of the clicked cell.
2. Check its current value (0 or 1).
3. Apply the corresponding rule:
   - **g1:** [reuse skill: cell-toggle | when: any cell click | provides: toggle cell value]
   - **g2/g3:** If the cell is **0**, [reuse skill: cell-toggle | when: cell value is 0 | provides: toggle to 1]
   - **g2/g3:** If the cell is **1**, no confirmed rule exists (do not assume behavior).
4. Verify that only the clicked cell is modified (no neighbor changes observed in H18).

## Verification
Confirm that:
- The cell's value is toggled via [reuse skill: cell-toggle] when applicable.
- No neighboring cells are modified (as per H18 observations).
- Unconfirmed rules for **g2** and **g3** when clicked on **1** are not applied.

## Constraints / Guardrails
- Only the clicked cell is modified (no neighbor effects).
- **g2** and **g3** rules for **1**-valued cells are untested and should not be assumed.
- Changes are applied simultaneously using the original board state.

## Output
State-transition rules for glyphs **g1**, **g2**, and **g3** with explicit reuse of [reuse skill: cell-toggle] for core cell toggling.
