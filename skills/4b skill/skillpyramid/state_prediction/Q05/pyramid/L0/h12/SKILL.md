---
name: state-prediction-q05-h12
description: |
  The skill identifies the rearrangement rules for keys K1 (B), K2 (R), and K3 (G) based on observed trajectories. Key patterns emerge from the steps:
---

The skill identifies the rearrangement rules for keys K1 (B), K2 (R), and K3 (G) based on observed trajectories. Key patterns emerge from the steps:

1. **K1 (B)**: When both B cards are in the **left half** (positions 1–3), they are swapped with the **two cards in the left half**. For example, in step 2, B cards at positions 1–2 are swapped with the third card (G55) and the fourth card (G72), resulting in the third card (R50) and fourth card (G72) in the after state.

2. **K2 (R)**: When both R cards are in the **right half** (positions 4–6), they are swapped with the **two cards in the right half**. In step 1, R cards at positions 5–6 are swapped with B49 (position 4) and G72 (position 4), leading to the first two positions (B63, B49) and third/fourth positions (G55, G72).

3. **K3 (G)**: When both G cards are in the **right half**, they are swapped with the **two cards in the right half**. In step 3, G cards at positions 4–5 are swapped with B63 (position 1) and B49 (position 2), resulting in G72 (position 1) and B63 (position 4).

**Unresolved Cases**:  
- The rule for **SPLIT** (one card in each half) is not tested in the provided trajectories.  
- The exact mechanics of swapping "two cards in the same half" when both are in the right half remain ambiguous, as the right half contains three cards.  

**Supported Rules**:  
- **BOTH_LEFT**: Swap the two cards of the color with the two cards in the left half.  
- **BOTH_RIGHT**: Swap the two cards of the color with the two cards in the right half.  
- **SPLIT**: Not observed in trajectories, so no rule is confirmed.  

**Trajectory Evidence**:  
- H12: K1 (B) in step 2 swaps left-half cards.  
- H12: K2 (R) in step 1 swaps right-half cards.  
- H12: K3 (G) in step 3 swaps right-half cards.  

This skill applies the observed rules to future instances, preserving ambiguity for untested scenarios.
