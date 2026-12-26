---
name: r03-next-state
description: Predict the complete state after one action.
---
## Transition rules

### K1 (AB inspection pair)
- **Direct (AB exists):** Remove a track connected to A or B (e.g., AD). Supported in H02/H12/H14.
- **Indirect (AB connected via others):** Remove BE (when indirect via D/E) or AD (when indirect via E). Observed in H02/H05/H10/H14/H20. Unresolved if indirect via other paths.
- **Disconnected (AB not connected):** Add AC. Confirmed in H02/H03/H04/H10/H14/H18/H20.

### K2 (CD inspection pair)
- **Direct (CD exists):** Add AE (unresolved, only H01/H12/H19 show this, conflicting with other cases).
- **Indirect (CD connected via others):** Add CD. Confirmed in H03/H04/H11/H12/H19.
- **Disconnected (CD not connected):** Remove BD (H02/H05/H06/H12/H13/H18) or add CD (H06/H13). Inconsistent behavior; remove BD is more common.

### K3 (BE inspection pair)
- **Direct (BE exists):** Remove BE. Confirmed in H02/H07/H12/H14/H17/H18/H19.
- **Indirect (BE connected via others):** Remove BC (when via D/E) or AD (when via A). Observed in H02/H12/H14/H17/H18/H20. Unresolved if indirect via other paths.
- **Disconnected (BE not connected):** Add DE. Confirmed in H02/H03/H07/H10/H12/H14/H17/H19.

## Key Observations
- K2's direct case (add AE) is inconsistent with other K2 behaviors (H01/H12/H19 vs H03/H04/H11).
- K1's indirect case varies (removes BE/AD) depending on indirect path (H02/H05/H10 vs H14/H20).
- K2's disconnected case (remove BD vs add CD) is unresolved but remove BD is more frequently observed.
- All K3 rules are consistently supported across multiple traces.
