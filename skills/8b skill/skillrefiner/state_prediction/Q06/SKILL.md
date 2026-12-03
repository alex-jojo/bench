name: q06-next-state
description: Predict the complete state after one action.

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-specific rearrangement rules
1. **For any key**: Pressing when both cards are in the same half (BOTH_LEFT/BOTH_RIGHT) splits them into opposite halves (SPLIT); pressing when split moves them to the same half (BOTH_LEFT/BOTH_RIGHT).
2. **Color-specific constraint**: Key presses only rearrange cards of their assigned color - no cross-color swaps allowed.

### Guardrails
- Avoid pressing keys when color is split unless both cards are in the same half.

### Case-specific behaviors
- **BOTH_LEFT**: Pressing the key swaps the two cards within the left half.
- **BOTH_RIGHT**: Pressing the key swaps the two cards within the right half.
- **SPLIT**: Pressing the key moves the left card to the right half (for K1/G, K3/R) or swaps the split cards (for K2/B).