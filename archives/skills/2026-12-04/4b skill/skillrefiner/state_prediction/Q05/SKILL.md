---
name: q05-next-state
description: Predict the complete state after one action.
---

## Transition rules

When a key is pressed, the two cards of its assigned color are rearranged based on their positions: 
- **BOTH_LEFT** (both in positions 1-3): move them to positions 1-2, swapping with adjacent cards in the same half.
- **BOTH_RIGHT** (both in positions 4-6): move them to positions 5-6, swapping with adjacent cards in the same half.
- **SPLIT** (one in each half): swap their positions to front (1) and back (6). 

**Guardrails**: 
- Only cards of the key's assigned color (K1=B, K2=R, K3=G) are affected by key presses.
- If cards are in the same half, they swap with adjacent cards in that half, not the opposite half.
- Pressing a key always costs one action, even if the queue remains unchanged.