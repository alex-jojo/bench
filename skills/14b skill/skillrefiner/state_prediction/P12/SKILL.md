---
name: p12-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Glyph-specific rules
**g1**:
- When clicked on **0**: Flip the clicked cell. If the clicked cell's **right** or **down** neighbors exist and are **1**, flip them **only if they were 1 before the click**.
- When clicked on **1**: Flip the clicked cell **only** (no neighbor changes).

**g2**:
- When clicked on **0**: Flip the clicked cell. If the **up** neighbor exists, flip it **only if it was 1 before the click**.
- When clicked on **1**: Flip the clicked cell. If the **right** or **up** neighbors exist, flip them **only if they were 1 before the click**. *Unresolved:* Conflicting observations suggest position-dependent behavior (e.g., H06 flips right, H17 flips up, H19 flips up and left).

**g3**:
- Always flip the clicked cell **only** (no neighbor changes), regardless of pre-action value.

### Key Observations
- **g1** (H01, H06, H17): Clicking 0 flips cell and right/down neighbors **only if they were 1**. Clicking 1 flips only cell.
- **g2** (H01, H06, H17, H19): Clicking 0 flips cell and up neighbor (if exists). Clicking 1 flips cell and right/up neighbors (conflicting patterns; see H06 vs. H17).
- **g3** (H01, H06, H18): Always flips only the clicked cell.

### Simultaneous Updates
- All changes occur **simultaneously** using the original board state before the action.
- **Unchanged cells**: Cells not specified in the rule or outside board boundaries remain unchanged.
- **No chained clicks**: Only the initial action is processed; no follow-up effects from neighbor flips.
