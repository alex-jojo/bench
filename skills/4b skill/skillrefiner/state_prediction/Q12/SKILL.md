```markdown
---
name: q12-next-state
description: Predict the complete state after one action.
---

## Transition rules
When pressing a key:
- For **K1 (B)**: If both B cards are in left half, move to right; if split, swap them; if both in right, move to front.
- For **K2 (G)**: If both G cards are in left half, move to front; if split, swap them; if both in right, move to left.
- For **K3 (R)**: If both R cards are in right half, move to front; if split, swap them; if both in left, move to right.

When cards are **SPLIT** (one in each half): Swap them between halves **regardless of key**.

If both cards of the inspected color are in the same half, move them to the opposite half. If split, swap them.
```