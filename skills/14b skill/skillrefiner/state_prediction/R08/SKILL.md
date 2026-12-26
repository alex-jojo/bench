---
name: r08-next-state
description: Predict the complete state after one action.
---
## Transition rules
### K1 (AB inspection pair)
- **Disconnected**: Add CE (supported by H01/H06/H17/H20)
- **Indirect**: Add AB (supported by H01/H06/H10/H13/H17)
- **Direct**: Unresolved (conflicting edits: removes BD, CE, or AD in H03/H06/H16/H17)

### K2 (CD inspection pair)
- **Direct**: Add AC (supported by H01/H10/H12/H14/H19)
- **Indirect**: Remove BC (supported by H01/H06/H07/H12/H14/H19)
- **Disconnected**: Add DE (supported by H01/H02/H07/H08/H12/H15)

### K3 (BE inspection pair)
- **Direct**: Remove BE (supported by H01/H03/H05/H07/H11/H13/H16/H17)
- **Indirect**: Add CD (supported by H01/H02/H12/H13/H15/H17)
- **Disconnected**: Remove AD (supported by H02/H04/H05/H07/H08/H13/H15/H16)

## Key observations
- K1's direct case lacks consistent target tracks (H03/H06/H16/H17 show BD, CE, or AD removals)
- K2's indirect case consistently removes BC (H01/H06/H07/H12/H14/H19)
- K3's rules are fully supported by multiple traces (H01/H02/H03/H04/H05/H07/H11/H12/H13/H15/H16/H17)
- Conflicts in K1's direct case are unresolved due to inconsistent edits across traces (H03/H06/H16/H17)
- All other rules are validated by ≥3 independent traces with no contradictions