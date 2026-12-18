---
name: r05-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Button Actions
- **K1 (AB)**: Toggles the AB track based on the pre-press relationship:
  - If AB is **direct**, remove AB.
  - If AB is **indirect** or **disconnected**, add AB.
- **K2 (CD)**: Toggles the CD track based on the pre-press relationship:
  - If CD is **direct**, remove CD.
  - If CD is **disconnected**, add CD.
- **K3 (BE)**: Toggles the BE track based on the pre-press relationship:
  - If BE is **direct**, remove BE.
  - If BE is **disconnected**, add BE.

### Relationship Determination
1. **Direct**: A direct track exists between the stations.
2. **Indirect**: Stations are connected via other stations (e.g., A-B via C-D).
3. **Disconnected**: No route exists between stations.

### Effect Application
- The button press **only modifies the inspection pair track** (AB, CD, or BE) as per the above rules.
- All other tracks remain unchanged unless explicitly modified by the button's action (e.g., AC removal in R05/H05 is an unresolved side effect not covered by the primary rule).

### Key Observations
- **Cluster 0 and 2** confirm toggling behavior for K1, K2, and K3 in most cases (e.g., R05/H02, R05/H06, R05/H19).
- **Unresolved interactions** (e.g., K1 removing AC in R05/H05) are not part of the primary rule and may require additional context.
- **Conflicts** (e.g., K1 failing to remove AB in R05/H16) are marked as exceptions and do not override the primary toggle logic.

### Example
If K1 is pressed when AB is **indirect**, AB is added. If pressed when AB is **direct**, AB is removed. All other tracks (e.g., AC, AD) remain unchanged unless explicitly modified by the button's action.
