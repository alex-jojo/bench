---
name: p12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-Specific Rules by Pre-Click State

- **g1**:
  - **On 0**: Toggles self, cell to the right (if in bounds), and cell directly below (e.g., clicking B in H17 toggles B, C, and E). Clip at boundaries.
  - **On 1**: Toggles self and cell directly below (e.g., clicking F toggles F and I). *Inconsistent data suggests toggling self and right (e.g., B→C in H05).*

- **g2**:
  - **On 0**: Toggles self and cell directly below (e.g., clicking D toggles D and E). *Some data shows toggling self, left neighbor, and above (e.g., E→B in H07-2).*
  - **On 1**: Toggles self and cell directly above (e.g., D→A in H07-3). *Inconsistent data suggests toggling self and left neighbor (e.g., A→C in H07-3).*

- **g3**:
  - **On 0**: Toggles only self (e.g., C, G, H in H05). *No observed behavior for 1-value clicks.*

### Key Factors
1. Always verify the clicked cell's pre-action value (0/1) before applying rules.
2. Apply all changes simultaneously using the original board state, clipping at boundaries (e.g., no out-of-bounds flips).
3. Do not trigger chained clicks.
4. Confirm final state matches the goal explicitly, even if transitions appear valid.

### Strategic Workflows
- **Goal-Aligned Clicking**: Prioritize clicking cells in the opposite state of the goal configuration first (e.g., click F when it's 0 if the goal requires it to be 1).
- **g1 Optimization**: Clear g1 cells with value 1 first to isolate transitions and reduce overlapping changes.
