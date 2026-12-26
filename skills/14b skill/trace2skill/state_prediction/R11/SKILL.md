---
name: r11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Relationship Classification
Classify the inspection pair's pre-press relationship:
- **Direct**: A direct track exists between the pair (e.g., AB present).
- **Indirect**: Stations are connected via other stations (e.g., A-B via C).
- **Disconnected**: No route exists between the pair.

### Button-Specific Conditional Rules
Apply these rules based on the inspection pair's relationship state:

- **K1 (AB)**:
  - *Direct*: Remove AB track.
  - *Disconnected*: Remove CD track.
  - *Indirect*: Add AB track.

- **K2 (CD)**:
  - *Direct*: Remove AD track.
  - *Disconnected*: Add CE or DE (e.g., CE if E is isolated, DE otherwise).
  - *Indirect*: Add CD track.

- **K3 (BE)**:
  - *Direct*: Add AC track.
  - *Disconnected*: Add BE track.
  - *Indirect*: Remove CE track.

### Edit Workflow
1. Identify the inspection pair from `inspection_pairs` (e.g., K3 → BE).
2. Classify the relationship state (direct/indirect/disconnected).
3. Apply the corresponding rule from the table above.
4. Ensure edits target only the inspection pair's track or related tracks (e.g., CE for K3's indirect case).

### Validation
- After editing, verify:
  1. Only the inspection pair's track or related tracks were modified.
  2. The edit aligns with the relationship state (e.g., K1's disconnected → remove CD, not AB).
  3. Unrelated tracks remain unchanged.
