---
name: state-prediction-q03-h13
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
- **K1 (G):**
  - **SPLIT (left and right):** Move the left G to position 3. *Evidence:* Trajectory H13, step 2 (G66 at position 1 → position 3).
  - **BOTH_RIGHT (positions 5 and 6):** Move the two Gs to positions 4 and 5. *Evidence:* Trajectory H13, step 4 (G66 and G75 at positions 5 and 6 → 4 and 5).

- **K2 (R):**
  - **BOTH_RIGHT (positions 4 and 5):** Swap the two R cards with the first two positions in the left half (positions 1 and 2). *Evidence:* Trajectory H13, step 1 (R26 and R95 at 4 and 5 → swapped with G66 and G75 in positions 1 and 2).
  - **BOTH_LEFT (positions 2 and 3):** Move the R cards to the right by one position each. *Evidence:* Trajectory H13, step 5 (R95 and R26 at 2 and 3 → 3 and 4).

- **K3 (B):**
  - **BOTH_LEFT (positions 1 and 2):** Swap the two B cards with the next two positions (positions 3 and 4). *Evidence:* Trajectory H13, step 3 (B84 and B87 at 1 and 2 → swapped with R95 and R26 in positions 3 and 4).

### Unresolved Cases
- **K2 (R) BOTH_LEFT:** The rule for moving R cards when both are in the left half is inferred but not fully validated by other steps. *Evidence:* Trajectory H13, step 5 shows movement but lacks direct confirmation.
- **K3 (B) SPLIT:** No observed case for split configuration. *Evidence:* No split scenario in the provided trajectory.

### Notes
- The rules are derived from observed changes in the queue for specific key presses and color positions. Unresolved cases may require further testing.
```
