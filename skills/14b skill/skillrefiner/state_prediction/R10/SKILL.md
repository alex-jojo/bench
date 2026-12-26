---
name: r10-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Button-specific rules

#### K1 (AB)
- **Disconnected**: Add AB (H01/H02/H04/H09/H10/H14/H15/H17/H18/H20)
- **Direct**: Remove AB (H01/H04/H08/H17/H18)
- **Indirect**: Add a track connected to A or B (e.g., BD, AE) (H05/H13/H16/H19). Unresolved: Target track varies (BD vs AE vs no change in H05/H13/H16).

#### K2 (CD)
- **Direct**: Remove CD (H01/H02/H04/H08/H09/H11/H12/H14/H17/H18/H20)
- **Disconnected**: Add BC (H01/H06/H08/H11/H14/H18/H20) or remove a track from the indirect path (e.g., BD, DE) (H05/H10/H12/H13/H19). Unresolved: Target track varies (BC vs BD vs DE).
- **Indirect**: Remove a track from the indirect path (e.g., DE, BD) (H01/H10/H12/H14/H19).

#### K3 (BE)
- **Disconnected**: Remove a track not directly related to BE (e.g., AD, CE) (H01/H06/H08/H12/H13/H17/H18) or add BE if indirectly connected (H02/H05/H09/H12/H14/H16/H20). Unresolved: Target track varies (AD vs CE vs BE).
- **Indirect**: Add BE (H01/H02/H05/H09/H12/H14/H16/H20) or add unrelated track (AC, BC) (H04/H08/H11/H15/H19).
- **Direct**: Remove BE (H01/H04/H08/H17) or add unrelated track (AC, BC) (H04/H08/H11/H15/H19). Unresolved: Target track varies (BE vs AC/BC).

### General principles
- Edits target any track, not necessarily the inspection pair (H01/H03/H07/H12/H13).
- When relationships are **direct**, the inspection pair track is toggled (add/remove). When **indirect** or **disconnected**, edits often affect unrelated tracks or indirect paths (H05/H10/H12/H13/H16/H19).
- Conflicts exist in K3 (disconnected/direct) and K2 (disconnected) cases, where target tracks are not consistently determined (H01/H04/H08/H12/H13/H15/H19).
