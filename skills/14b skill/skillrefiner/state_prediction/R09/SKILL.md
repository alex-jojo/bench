---
name: r09-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Button-specific track modification rules

**K1 (AB inspection pair):**
- When AB is **indirect** (connected via other stations): Add AB (supported by H01/H04/H09/H14/H17)
- When AB is **disconnected**: Remove AE (H01/H04/H09/H14/H16)
- When AB is **direct**: Add DE (H01/H04/H13/H14/H16/H18/H19)

**K2 (CD inspection pair):**
- When CD is **direct**: Remove CD (H01/H02/H03/H04/H07/H08/H12/H13/H14/H18/H19/H20)
- When CD is **disconnected**: Add BD (H01/H03/H04/H07/H08/H12/H14/H18/H19/H20)
- When CD is **indirect**: Add AC (H01/H04/H07/H08/H12/H14/H18/H20)

**K3 (BE inspection pair):**
- When BE is **direct**: Remove BC (H04/H09/H13/H14/H17/H19)
- When BE is **disconnected**: Add BE (H02/H04/H09/H13/H14/H17/H18/H19/H20)
- When BE is **indirect**: Remove AD (H01/H02/H04/H06/H07/H08/H11/H12/H15/H17)

### Unresolved/Conflicting Cases
1. **K1 (AB direct)**: Some instances add DE (H01/H13/H14/H16/H18/H19) but others show no change (H16 step 6). No clear pattern for alternate targets.
2. **K2 (CD indirect)**: Adds AC in most cases (H01/H04/H07/H08/H12/H14/H18/H20) but H03 step 6 shows AC added when CD is disconnected, not indirect.
3. **K3 (BE indirect)**: Removes AD (H01/H02/H04/H06/H07/H08/H11/H12/H15/H17) but H15 step 1 shows AD removed when BE was connected via A-D-B, not C-D-A.

### Key Observations
- K2's AC/BD additions depend on CD's connectivity state (H01/H04/H12/H14/H20)
- K3's AD removal is consistent for BE indirect (H01/H02/H04/H06/H07/H08/H11/H12/H15/H17)
- K1's AE removal occurs when AB is disconnected (H01/H04/H09/H14/H16)
- Direct relationship always triggers removal of the inspection pair's track (K1: DE added when AB is direct, K2: CD removed when direct, K3: BC removed when BE is direct)

### Fallback Rules
- If a button's inspection pair is **direct**, remove the inspection pair's track (K2: CD, K3: BC, K1: no direct removal rule)
- If a button's inspection pair is **disconnected**, add a track connecting to the inspection pair (K2: BD/AC, K3: BE, K1: AB)
- If a button's inspection pair is **indirect**, remove a track not in the inspection pair (K3: AD, K2: no indirect removal rule, K1: no indirect removal rule)

### Edge Cases
- When multiple paths exist (e.g., CD connected via B or E), AC/BD additions depend on which path was used (H04/H12/H20)
- K3's BE indirect state may remove AD or AE depending on the indirect path (H07/H15)
- K1's AB indirect state may add AB or remove AE depending on initial connectivity (H04/H14/H16)
