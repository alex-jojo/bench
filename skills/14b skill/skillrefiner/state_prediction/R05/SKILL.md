---
name: r05-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Button-specific rules based on inspection pair relationships
#### K1 (AB)
- **Disconnected**: Add AB directly (supported by H03/H08/H12/H19/H20).
- **Direct**: Add DE (supported by H03/H08/H11/H16/H20). 
- **Indirect**: Remove a track connected to A or B (e.g., AC, BC, AE) (supported by H02/H04/H09/H12/H18). *Unresolved: No consistent target track identified.*

#### K2 (CD)
- **Direct**: Remove CD (supported by H02/H05/H11/H12/H17/H20).
- **Disconnected**: Remove AE (supported by H03/H08/H09/H12/H18/H20).
- **Indirect**: Add BC (supported by H02/H05/H11/H12/H17/H20).

#### K3 (BE)
- **Disconnected**: Add CE (supported by H02/H03/H08/H10/H12/H18/H20).
- **Indirect**: Add BE (supported by H04/H10/H14/H20).
- **Direct**: Remove BE (supported by H10/H12/H16/H20). *Exception: H02 step 5 removed BD instead of BE when BE was direct.*

### Key observations
- **K1 indirect**: H02 step 3 (remove AC), H04 step 1 (remove AC), H09 step 1 (remove AC), H12 step 2 (remove AC), H18 step 2 (remove AC) vs. H02 step 7 (add DE) when AB was direct.
- **K3 direct**: H10 step 7 (remove BE) vs. H02 step 5 (remove BD) when BE was direct.
- **K2 indirect**: Consistently adds BC (H02/H05/H11/H12/H17/H20).