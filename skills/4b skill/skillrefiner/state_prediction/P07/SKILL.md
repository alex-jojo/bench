---
name: p07-next-state
description: Predict the complete state after one action.
---

## Transition rules

### g1
- Flips the clicked cell regardless of its value (0→1 or 1→0). No neighbor changes. 
- **Evidence**: H10 (C→1, G→1), H11 (G→0), H13 (I→0), H18 (C→1), H19 (I→0).

### g2
- Flips the clicked cell **only if it is 1** (1→0). If clicked as 0, no change. 
- **Evidence**: H10 (B→0, H→0), H11 (A→0), H13 (H→1), H15 (H→0), H18 (H→1). 
- **Conflict**: H13 (H→0→1) suggests flip on 0, but resolved by H19 (H→0→1) as per rule.

### g3
- Flips the clicked cell. 
  - **If clicked as 1**: Flip cell and **left/down neighbors**. 
  - **If clicked as 0**: Flip **left neighbor if it is 0**. 
- **Evidence**: H10 (B→0, A→1), H11 (D→1, G→0), H13 (B→0, A→1), H14 (E→1, D→1), H15 (D→1, B→0), H16 (D→1, B→0). 
- **Unresolved**: Behavior when clicked as 0 and left neighbor is 1 (H11).

## Key observations
- **H13**: g2 (H, 0→1) flips to 1, consistent with rule (0→1). 
- **H11**: g3 (B, 1→0) flips cell and left neighbor (A→1), consistent with rule. 
- **H15**: g3 (D, 0→1) flips cell and left neighbor (B→0), consistent with rule. 
- **H16**: g3 (D, 0→1) flips cell and left neighbor (B→0), consistent with rule. 

