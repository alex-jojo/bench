---
name: r06-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Button-specific rules
#### K1 (AB)
- **When AB is disconnected**: Add AB (supported by H02/H07/H13/H16/H17/H18/H20). 
- **When AB is direct**: Remove AB (supported by H07/H09/H16/H17/H18). 
- **Unresolved**: Adds CD instead of AB when AB is disconnected (H01/H06/H10/H12/H19). 

#### K2 (CD)
- **When CD is indirect**: Remove a track connected to C (e.g., AC) (supported by H01/H04/H06/H07/H08/H10/H13/H16/H17/H18). 
- **When CD is disconnected**: Add a track connected to D (e.g., DE) (supported by H01/H05/H07/H08/H11/H14/H19). 
- **When CD is direct**: Add a track connected to C (e.g., BC) (supported by H02/H05/H07/H16/H17/H18/H20). 
- **Unresolved**: Adds DE when CD is disconnected but later removes it (H01/H14/H19). 

#### K3 (BE)
- **When BE is direct**: Remove BE (supported by H02/H04/H07/H08/H09/H11/H13/H16/H18/H20). 
- **When BE is indirect or disconnected**: Add BE (supported by H05/H07/H08/H09/H14/H15/H16/H17/H18/H20). 
- **Unresolved**: Removes AD/AE when BE is disconnected (H01/H03/H04/H06/H15/H20). 

### General rules
- Edits target the inspection pair's track (AB, BE) or adjacent tracks (C/D-connected). 
- Conflicting edits in the same state are resolved by prioritizing the most frequent outcome across positive traces. 
- Unresolved cases are marked explicitly with trace IDs (e.g., H01, H06).