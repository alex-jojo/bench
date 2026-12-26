---
name: r02-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Button-specific edit rules based on inspection pair relationships
#### K1 (AB inspection pair)
- **If AB is disconnected (no route)**: Add AB. *Exceptions:* In H05/H08/H17, K1 removes CE instead of adding AB when AB is disconnected (unresolved variation).
- **If AB is indirect (connected via other stations)**: Add AB. *Support:* H02/H15/H19/H20.
- **If AB is direct (track exists)**: Add CD. *Support:* H02/H14/H19/H20. *Exception:* H18-5 shows no effect when CD already exists.

#### K2 (CD inspection pair)
- **If CD is direct (track exists)**: Remove CD. *Support:* H01/H03/H05/H08/H12/H14/H17/H18/H19/H20.
- **If CD is disconnected (no route)**: Add BC. *Support:* H01/H03/H06/H08/H12/H14/H17/H19/H20. *Exception:* H01/H03/H12 show removal of AD instead of adding BC when CD is indirectly connected (unresolved variation).
- **If CD is indirect (connected via other stations)**: Remove AD or add BC. *Unresolved:* H01/H03/H12 show inconsistent edits (AD removed vs BC added).

#### K3 (BE inspection pair)
- **If BE is disconnected (no route)**: Add BE. *Support:* H05/H08/H13/H15/H17/H19/H20. *Exception:* H01/H06/H12/H14 show addition of DE instead of BE when BE is indirectly connected (unresolved variation).
- **If BE is direct (track exists)**: Remove BE. *Support:* H01/H05/H06/H08/H14/H17/H19/H20.
- **If BE is indirect (connected via other stations)**: Add DE. *Support:* H01/H06/H12/H14. *Exception:* H08/H13 show addition of BE instead of DE when BE is indirectly connected (unresolved variation).

## Key Observations
- K1's rule for direct AB (add CD) conflicts with H18-5 (no effect if CD exists). *Resolution:* Only add CD if it does not already exist.
- K2's edit for indirect CD is inconsistent between removing AD (H01/H03/H12) and adding BC (H06/H14/H19/H20). *Resolution:* Add BC as primary action; AD removal is an unresolved alternative.
- K3's edit for indirect BE is inconsistent between adding BE (H08/H13) and DE (H01/H06/H12/H14). *Resolution:* Add BE as primary action; DE addition is an unresolved alternative.
