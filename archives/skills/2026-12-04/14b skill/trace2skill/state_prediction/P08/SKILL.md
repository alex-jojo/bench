# Complete skill directory

## File SKILL.md

---
name: p08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-Specific Transition Rules

- **g1**:
  - When clicked **1**: Toggle the clicked cell and the cell **directly below** (e.g., B → E in P08). Do not affect other cells.
  - When clicked **0**: Toggle only the clicked cell (no downward effect).

- **g2**:
  - When clicked **1**: Toggle the clicked cell and the cell **to the left** (e.g., G → F in P08). Do not assume adjacency beyond this.
  - When clicked **0**: Toggle only the clicked cell.

- **g3**:
  - When clicked **any value (0/1)**: Toggle the clicked cell and its **right neighbor** (e.g., H → I in P08). Clip at board boundaries (no wrap-around).

### Critical Implementation Notes
- All changes occur **simultaneously** using the **original pre-click state**.
- Apply clipping at board boundaries (e.g., rightmost cell has no right neighbor).
- Do not trigger chained clicks (e.g., flipping a cell due to another's change does not count as a new action).

### Reference Material
For detailed examples of these rules in action, see [references/transition-rule-evidence.md](references/transition-rule-evidence.md). This file contains observed before/after states for each glyph-value combination.

## Strategic Click Evaluation

1. After applying a transition rule, immediately compare the resulting state to the goal state.
2. Prioritize clicking cells that:
   - Have discrepancies between current and goal states
   - Are part of glyphs with rules that can resolve multiple discrepancies (e.g., g1 affects two cells)
3. If the final state does not match the goal, consider alternative click sequences even if individual rules were applied correctly.


## File references/transition-rule-evidence.md

# Transition Rule Evidence

## Observed Examples

### g1 (toggle with downward effect)
- Clicking **g1 on 1** (e.g., B in P08) toggles itself and the cell below (E).
- Clicking **g1 on 0** toggles only itself.

### g2 (toggle with left neighbor effect)
- Clicking **g2 on 1** (e.g., G in P08) toggles itself and the cell to the left (F).
- Clicking **g2 on 0** toggles only itself.

### g3 (toggle with right neighbor effect)
- Clicking **g3 on 0 or 1** (e.g., H → I in P08) toggles itself and the right neighbor (if within bounds).

