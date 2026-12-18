---
name: state-prediction-q04-h10
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 with reused atomic operations
---

## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
- **K2 (G):**
  - **BOTH_LEFT:** Move both green cards one position to the right.  
    *Example:* Step 1 (G at 2,3 → 3,4).
  - **BOTH_RIGHT:** Move the left green card to the front, the right green card to the end.  
    *Example:* Step 5 (G at 5,6 → 1,6).

- **K3 (B):**
  - **SPLIT:** Swap the two blue cards with the green cards in positions 4 and 6.  
    *Example:* Step 2 (B at 1,5 → B at 1,5; G at 4,6 → G at 6,3).

- **K1 (R):**
  - **SPLIT:** [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for R | provides: move right red card to left half]  
    *Example:* Step 3 (R at 2,4 → 2,3).
  - **BOTH_LEFT:** Move the blue cards one position to the right.  
    *Example:* Step 4 (B at 1,4 → 1,6).

### Unresolved Cases
- **K3 (B) with BOTH_LEFT/BOTH_RIGHT:** No clear pattern observed in the trajectory.
- **K1 (R) with BOTH_RIGHT:** No steps provided to infer the rule.
- **K3 (B) with SPLIT:** The observed effect may involve indirect swaps with green cards, but this is speculative.

### Observations
- The rules for K2 and K1 are partially inferred from steps where the color's cards were in specific positions.
- The trajectory does not reach the goal, so the rules are not fully validated.
- The action for K3 in SPLIT may involve swapping with non-target cards, but this requires further evidence.
