---
name: state-prediction-q09-h11
description: |
  Skill: Key Rearrangement Rules for Q09 Instance
---

```markdown
### Skill: Key Rearrangement Rules for Q09 Instance

**Supported Rules:**
- **K1 (R):** When the two R cards are split (one in left half, one in right), move the left R card to the right half and the right R card remains in the right half.
- **K2 (B):** When the two B cards are split, move the right B card to the left half and the left B card remains in the left half.
- **K3 (G):** When the two G cards are split, move the left G card to the right half and the right G card remains in the right half.

**Applicability:**
- These rules are derived from the observed trajectories where each key press resulted in the specified rearrangement when the cards were split.
- The rules apply consistently to the given key-color mappings (K1: R, K2: B, K3: G).

**Unresolved Cases:**
- The rules do not account for scenarios where the two cards of the key's color are both in the left half (BOTH_LEFT) or both in the right half (BOTH_RIGHT). The trajectories provided only include split cases, so these cases remain untested and require further evidence to confirm their behavior.

**Evidence:**
- **Trajectory H11:** The observed steps confirm the split-case rearrangements for all three keys. For example, K1 (R) and K3 (G) moved split cards to the right half, while K2 (B) moved split cards to the left half.
- **Terminal Outcome:** The reward of 0 indicates the goal was not reached within the budget, but individual steps followed the identified rules.

**Notes:**
- The rules are based on the provided trajectories and do not assume any additional behavior outside the observed cases.
- Further testing is needed for BOTH_LEFT and BOTH_RIGHT scenarios to fully define the key's effects.
```
