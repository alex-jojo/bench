---
name: r12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Edit Target Determination
- The inspection pair assigned to the button **strictly determines** the target track for the edit (e.g., K1 → AB, K3 → BE). No deviation is allowed.
- The pre-press relationship (direct/indirect/disconnected) determines whether to **add** or **remove** the track, but **not** the target track.
- For the same button and relationship, the edit operation must be **consistent** (e.g., K1 with disconnected relationship always adds AB).

### Relationship-Specific Edit Rules
- **Direct relationship**: Remove the inspection pair's track (e.g., if K3's pair BE is direct, remove BE)
- **Disconnected relationship**: Add the inspection pair's track (e.g., if K2's pair CD is disconnected, add CD)
- Always target the inspection pair's specific track, never unrelated tracks like AD or BD.

- **Existence Check Before Removal**: Before removing a track, verify it exists in the current state. Removing non-existent tracks is invalid.
- **Goal Track Preservation**: Goal tracks (AB, AD, AE, BE) must be maintained until the final step. Do not remove them unless explicitly required by the action and always restore them if altered.

## Validation Checkpoints
After applying an action:
1. Verify the edit target matches the button's inspection pair (e.g., K1 → AB, K3 → BE)
2. Confirm the operation (add/remove) aligns with the pre-press relationship
3. Ensure no unrelated tracks were modified
4. Check existence of target track before removal to avoid invalid operations

## Transition Rules Table

| Action | Inspection Pair | Pre-Press Relationship | Operation     |
|--------|-----------------|------------------------|---------------|
| K1     | AB              | disconnected           | Add AB        |
| K1     | AB              | directly connected     | Remove AB     |
| K1     | AB              | indirectly connected   | No change     |
| K2     | CD              | disconnected           | Add CD        |
| K2     | CD              | directly connected     | Remove CD     |
| K2     | CD              | indirectly connected   | No change     |
| K3     | BE              | disconnected           | Add BE        |
| K3     | BE              | directly connected     | Remove BE     |
| K3     | BE              | indirectly connected   | No change     |

Apply the operation in the table for the corresponding action and relationship. These rules are derived from consistent success patterns in the analysis records.

## Relationship-Specific Actions

Each button has a fixed relationship-to-action mapping for its inspection pair:

- **K1 (AB):**
  - *disconnected*: Add AB track
  - *direct*: Remove AB track
  - *indirect*: No change

- **K2 (CD):**
  - *disconnected*: Add CD track
  - *direct*: Remove CD track
  - *indirect*: No change

- **K3 (BE):**
  - *disconnected*: Add BE track
  - *direct*: Remove BE track
  - *indirect*: No change

## Button-Specific Rules

Each button action must strictly target the track defined in `inspection_pairs`:
- **K1 (AB):** Add/remove the AB track only. If AB exists in `before`, remove it; if absent, add it.
- **K2 (CD):** Add/remove the CD track only. If CD exists in `before`, remove it; if absent, add it.
- **K3 (BE):** Add/remove the BE track only. If BE exists in `before`, remove it; if absent, add it.

**Critical Constraint:** No other tracks may be modified. All other tracks must remain unchanged from `before` unless explicitly targeted by the inspection pair.
