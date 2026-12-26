---
name: p02-next-state
description: Predict the complete state after one action.
---
## Transition rules
### g1
- **Clicked on 0**: Flip the clicked cell only.
- **Clicked on 1**: Flip the clicked cell and its **down** neighbor (if within bounds). 
  - *Example*: Clicking A (row 1) flips A and D (row 2, same column). Clicking H (row 3) flips only H (no down neighbor).

### g2
- **Clicked on 0 or 1**: Flip the clicked cell only. 
  - *Exception*: Observation H15-5 shows clicking D (g2, 0) flipped D and its right neighbor E. This contradicts the majority of observations (H01-1, H04-2, H07-1, etc.), but the rule is based on consistent evidence.

### g3
- **Clicked on 0**: Flip the clicked cell only. 
  - *Conflict*: Observation H19-3 shows clicking B (g3, 0) flipped B and its down neighbor E, but other observations (H09-2, H18-5) show only the cell flipped. This remains unresolved.
- **Clicked on 1**: Flip the clicked cell and its **right** neighbor (if within bounds). 
  - *Example*: Clicking B (row 1, column 2) flips B and C (row 1, column 3). Clicking I (row 3, column 3) flips only I (no right neighbor).

## Key Observations
- **g1 on 1**: H11-1 (A→D), H19-1 (A→D), H13-5 (H→H only). 
- **g2 on 0**: H01-1 (E→E only), H04-2 (E→E only), H15-5 (D→E). 
- **g3 on 0**: H09-2 (B→B only), H19-3 (B→E), H18-5 (B→B only). 
- **g3 on 1**: H02-3 (G→H), H11-3 (B→C), H13-1 (G→H).