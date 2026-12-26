# Complete skill directory

## File SKILL.md

---
name: p10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Test both states**: For each glyph, click buttons in both 0 and 1 states to fully determine transition rules.
2. **Document observed effects**: Record how each glyph affects neighboring cells based on its pre-click state (0/1). Do not assume rules without direct observation.
3. **Validate assumptions**: Compare inferred rules against all available before/after state pairs in the task log.

### Glyph-Specific Rules
- **g1**: Toggles only the clicked cell, regardless of its pre-click value (0 or 1). Confirmed in steps 2/4 of H08.
- **g2**: Confirmed to toggle only itself when clicked on 1 (step 2 G click). **Unresolved**: No evidence exists for g2 clicked on 0; this must be explicitly noted as an unknown.
- **g3**: Clicking toggles:
  - The clicked cell **and its left neighbor** if the cell was 0 before clicking (observed in H08 step 1).
  - **Only the clicked cell** if the cell was 1 before clicking (observed in H08 step 3).
Same-glyph buttons share these rules; always check the pre-click value before applying transitions.

### Validation Checkpoints
1. Verify the clicked cell's pre-action value (0 or 1) before applying rules.
2. Explicitly check if the left/right neighbor exists (within bounds) before toggling it.
3. Apply all changes simultaneously using the original board state.
4. Clip at board boundaries (e.g., leftmost column has no left neighbor).
5. Do not trigger chained clicks from this action.

### Strategic Approaches
- **Toggle-Based Correction**: When a cell's value differs from the goal, clicking it toggles its value (0↔1) to correct mismatches.
- **Prioritize Goal-Discrepancy Cells**: Focus clicks on cells that currently mismatch the goal state to incrementally reduce discrepancies.
- **Revisit Cells for Final Alignment**: Re-clicking previously modified cells can correct over-corrections or finalize alignment.
- **High-Impact Moves**: Prefer buttons that affect multiple target cells (e.g., g2 in column 1/2) to accelerate goal completion.

### Procedural Steps
- **Systematic Cell-by-Cell Adjustment**: Address each cell sequentially in A→B→C→D→E→F→G→H→I order to avoid interaction complications and ensure deterministic outcomes.
- **Iterative Correction with Repeated Clicks**: Repeated clicks on the same cell reverse unintended changes, allowing iterative refinement.

See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for confirmed glyph behaviors observed in this task.


## File references/transition-rule-evidence.md

# Transition Rule Evidence
## Observed Behaviors
- **g1**: Toggles only self (0↔1) regardless of pre-click state (Confirmed: H08 steps 2/4).
- **g3**: Toggles self and left neighbor if pre-click was 0 (H08 step 1); toggles only self if pre-click was 1 (H08 step 3).
- **g2**: Toggles only self when clicked on 1 (G click in step 2). **Unresolved**: No evidence for g2 clicked on 0.

## Discrepancies
- **g3**: Patch 4 notes row-flip on 0 (H18), but H08 only confirms left-neighbor toggle. Further validation required.

