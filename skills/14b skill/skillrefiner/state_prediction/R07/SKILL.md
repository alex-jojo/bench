---
name: r07-next-state
description: Predict the complete state after one action.
---
## Transition rules
### K1 (AB inspection pair)
- When AB is **direct**:
  - Add **CE** (supported by H02/H11/H14/H17/H19)
- When AB is **disconnected**:
  - Add **AC** (H01/H03/H07/H09/H12/H17/H20)
- When AB is **indirect**:
  - Remove **BD** if present (H01/H03/H07/H12/H17)
  - *Unresolved*: Some cases show no change (H04-7) or removal of AC (H08-8)

### K2 (CD inspection pair)
- When CD is **direct**:
  - Remove **CD** (H01/H03/H04/H05/H06/H08/H11/H12/H14/H17/H18/H19)
- When CD is **disconnected**:
  - Add **BE** (H01/H02/H03/H09/H12/H17/H18/H20)
- When CD is **indirect**:
  - Remove **AD** if present (H01/H05/H06/H07/H12/H17/H18)
  - *Unresolved*: Some cases show no change (H04-5)

### K3 (BE inspection pair)
- When BE is **disconnected**:
  - Add **DE** (H01/H02/H03/H07/H08/H09/H12/H14/H17/H18/H19)
- When BE is **indirect**:
  - Add **BE** (H02/H05/H06/H07/H08/H11/H12/H19)
- When BE is **direct**:
  - Remove **AB** if present (H09/H12/H14/H17/H18/H19)
  - *Unresolved*: H02-4 shows removal of BD (inconsistent with BE-based rule)

## Key Observations
- **H02-4** (K3 removes BD) contradicts BE-based rules but is isolated
- **H08-8** (K1 removes AC when AB is disconnected) is inconsistent with AC addition rule
- **H12-8** (K1 removes BD when AB is disconnected) conflicts with K1's indirect rule
- **H17-3** (K2 removes AD when CD is indirect) is consistent with observed pattern
- **H19-3** (K3 removes AD when BE is direct) is an outlier but included as exception