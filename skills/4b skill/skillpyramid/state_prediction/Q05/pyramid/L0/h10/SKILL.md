---
name: state-prediction-q05-h10
description: |
  Skill: Key Rearrangement Rules for Q05 Instance
---

```markdown
# Skill: Key Rearrangement Rules for Q05 Instance

**Supported Rules:**
- **K1 (Blue):** When cards are split (one in left, one in right), move the right card to the left half. When both in left, move the right card to the right half.
- **K2 (Red):** When cards are split, swap positions to ensure one in left and one in right. When both in right, swap to left and right.
- **K3 (Green):** When cards are split, move the right card to the left half. When both in left, swap to right and left.

**Applicability:**
- **K1** applies to blue cards (B70, B58) in split or left positions.
- **K2** applies to red cards (R18, R96) in split or right positions.
- **K3** applies to green cards (G14, G95) in split or left positions.

**Unresolved Cases:**
- **K2** behavior in steps where cards are split but remain in split positions (e.g., step 4, step 6) may require further evidence to confirm if the rule is a swap or a static split.
- **K3** behavior in step 2 (split cards remain split) may indicate a rule that only affects cards in left positions.

**Evidence from Trajectories:**
- **H10**: K3 (split) moves right green card to left in step 1, but leaves it split in step 2.
- **H10**: K1 (split) moves right blue card to left in step 3, then swaps to right in step 5.
- **H10**: K2 (split) maintains split positions in steps 4 and 6, suggesting a static split rule.

**Conclusion:**
The rules are supported by observed card movements, but some ambiguities remain for K2 and K3 in split scenarios. Further trajectories are needed to confirm rules for K2 when cards are split and K3 when cards are in the right half.
```
