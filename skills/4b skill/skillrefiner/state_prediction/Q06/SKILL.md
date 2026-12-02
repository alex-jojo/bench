```markdown
---
name: q06-next-state
description: Predict the complete state after one action.
---

## Transition rules
When pressing a key, swap the two cards of its assigned color based on their positions:
- If split (one in each half): Move the left card to the left half and the right card to the end (for K1/G, K2/B, K3/R)
- If both in same half (BOTH_LEFT/BOTH_RIGHT): Swap them within that half

Add guardrail: For split cases, cards are moved to opposite ends regardless of color. For same-half cases, swap positions.
```