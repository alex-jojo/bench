---
name: r01-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Button-specific edits based on inspection pair relationships

#### K1 (AB)
- **If AB is direct**: Remove AB (observed in H01/H05/H06/H09/H12/H14/H17/H18/H19)
- **If AB is disconnected**: Add AE (observed in H03/H05/H06/H07/H10/H12/H16/H17/H20)
- **If AB is indirect**: Remove CD (observed in H01/H05/H06/H09/H10/H12/H15/H17/H19)

#### K2 (CD)
- **If CD is direct**: Remove CD (H01/H05/H09/H12/H14/H17/H18) **OR** Remove AC (H03/H15/H18/H19) [unresolved conflict]
- **If CD is disconnected**: Add BC (H06/H12/H16/H17/H19) **OR** Add AD (H06/H10/H13/H15/H16/H17/H18) [unresolved ambiguity]
- **If CD is indirect**: Add AD (H06/H10/H13/H15/H16/H17/H18) **OR** Add BC (H06/H12/H16/H17/H19) [unresolved ambiguity]

#### K3 (BE)
- **If BE is direct**: Remove BE (H01/H05/H06/H07/H09/H12/H14/H17/H18/H19)
- **If BE is indirect** (e.g., B-D-E): Remove DE (H01/H05/H06/H08/H10/H11/H12/H14/H17/H19)
- **If BE is disconnected**: Add BE (H03/H05/H07/H09/H10/H12/H14/H17/H19)

## Key Observations
- K3 rules are consistent across all tested conditions (H01/H05/H06/H08/H10/H11/H12/H14/H17/H19)
- K1's indirect rule (remove CD) is consistently applied despite unrelated tracks (H01/H05/H06/H09/H10/H12/H15/H17/H19)
- K2's direct case shows conflicting edits (remove CD vs. remove AC) in H03/H15/H18/H19
- K2's indirect/disconnected cases show inconsistent target tracks (add AD vs. add BC) in H06/H10/H12/H13/H15/H16/H17/H18/H19
- K1's disconnected case (add AE) is consistently applied even when other tracks exist (H03/H05/H06/H07/H10/H12/H16/H17/H20)
