---
name: state-prediction-p11-h06
description: |
  Skill: State-Transition Rules for Glyphs in Instance P11 (with cell-toggle reuse)
---

# State-Transition Rules for Glyphs in Instance P11

## Purpose
Define how clicking each glyph (g1, g2, g3) affects the board state in instance P11, using the atomic `cell-toggle` operation where applicable.

## When to Use
When analyzing or simulating state transitions for instance P11's glyphs during gameplay.

## Inputs / Expected Context
- A 3×3 grid of cells with values 0 or 1.
- Observations of cell values before and after clicks on specific glyphs.
- Knowledge of glyph-specific rules (e.g., g3's conditional toggle).

## Workflow
1. **g1 (Glyph g1)**:
   - [reuse skill: cell-toggle | when: clicking g1 cell | provides: toggle cell's value 0 ↔ 1]
   - Apply the atomic toggle operation to the clicked g1 cell using `cell-toggle`.

2. **g2 (Glyph g2)**:
   - [reuse skill: cell-toggle | when: clicking g2 cell | provides: toggle cell's value 0 ↔ 1]
   - Apply the atomic toggle operation to the clicked g2 cell using `cell-toggle`.

3. **g3 (Glyph g3)**:
   - Check if the clicked g3 cell is 0:
     - If 0, [reuse skill: cell-toggle | when: clicking g3 cell (value 0) | provides: toggle cell's value 0 → 1]
     - If 1, do nothing.
   - Supporting evidence: 
     - Clicking **A** (g3) when it was **0** changed it to **1**.
     - Clicking **I** (g3) when it was **0** changed it to **1**.
   - Unresolved case: Clicking a g3 cell that is **1** (e.g., H in the initial state) has not been tested.

## Verification
- For g1 and g2: Confirm that the clicked cell's value is toggled (0 ↔ 1) using the `cell-toggle` skill's verification.
- For g3: Verify that the cell's value is toggled **only if it was 0** before the click.

## Constraints / Guardrails
- For g1 and g2: Do not modify neighboring cells or trigger chained clicks.
- For g3: No effect on neighboring cells, but only toggle if the cell is 0.
- Boundary clipping: Only modify cells within the 3×3 grid.

## Output
- For g1 and g2: The clicked cell's value is toggled (0 ↔ 1).
- For g3: The clicked cell's value is toggled **only if it was 0**; otherwise, no change.
