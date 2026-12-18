---
name: state-prediction-q04-h16
description: |
  Skill: Rearrangement Rules for Keys Based on Color and Position Cases with Reused Atomic Operation
---

### Skill: Rearrangement Rules for Keys Based on Color and Position Cases with Reused Atomic Operation

#### **Supported Rules**  
1. **Key K2 (Color G)**:  
   - **Split Case**: When both G cards are in split positions (one in first half, one in second half), [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for G | provides: move right G card to left half].  
     - *Example*: Initial positions `3 (G27)` and `6 (G98)` → After pressing K2, G cards are at `5 (G98)` and `6 (G27)`.  

2. **Key K3 (Color B)**:  
   - **Split Case**: When both B cards are in split positions, [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for B | provides: move right B card to left half].  
     - *Example*: Initial positions `2 (B23)` and `6 (B98)` → After pressing K3, B cards are at `2 (B23)` and `4 (B98)`.  

3. **Key K1 (Color R)**:  
   - **Split Case**: When both R cards are in split positions (one in first half, one in second half), [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for R | provides: move right R card to left half].  
     - *Example*: Initial positions `1 (R83)` and `5 (R99)` → After pressing K1, R cards are at `3 (R99)` and `5 (R83)`.  
   - **BOTH_LEFT Case**: When both R cards are in the first half, pressing K1 swaps the R cards with cards in the second half, creating a cyclic rotation of the second half's cards.  
     - *Example*: Initial positions `1 (R83)` and `3 (R99)` → After pressing K1, the second half's cards (`B98`, `G98`, `G27`) are rotated to `G98`, `G27`, `B98`.  

#### **Unresolved Cases**  
- **K1 in BOTH_RIGHT**: No evidence in the trajectory to determine rules for this case.  
- **K2 and K3 in BOTH_LEFT/BOTH_RIGHT**: No observed examples for these scenarios.  

#### **Observations**  
- The rules for K2 and K3 in split cases are consistent with moving one card to the right half while preserving the other, as abstracted by the reused atomic operation.  
- K1's action in BOTH_LEFT introduces a cyclic rotation of the second half, but its behavior in other cases remains untested.  
- The terminal reward of `0` indicates the goal state was not achieved within the budget, but the steps provide partial progress toward rearranging cards.  

#### **Citations**  
- Trajectory `H16` steps 1–3 and 4–6 demonstrate the observed rules for K2, K3, and K1 in split/BOTH_LEFT cases.
