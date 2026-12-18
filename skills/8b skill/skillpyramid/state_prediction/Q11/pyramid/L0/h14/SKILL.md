---
name: state-prediction-q11-h14
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3

## Supported Rules
- **K1 (R)**: 
  - **Both_LEFT**: Move both R cards to the right half (positions 4-6). 
  - **Split**: Move the left R card right by one position and the right R card left by one position.
  - **Both_RIGHT**: Move both R cards to the left half (positions 1-3).

- **K2 (G)**: 
  - **Both_LEFT**: Move both G cards to the right half (positions 4-6). 
  - **Split**: Move both G cards to the left half (positions 1-3).
  - **Both_RIGHT**: Move both G cards to the left half (positions 1-3).

- **K3 (B)**: 
  - **Both_LEFT**: Move both B cards to the right half (positions 4-6). 
  - **Split**: Move both B cards to the left half (positions 1-3).
  - **Both_RIGHT**: Move both B cards to the left half (positions 1-3).

## Applicability
- **K1 (R)**: Observed in steps 2 and 4, where R cards were split (positions 1/6 and 2/6) and moved accordingly.
- **K2 (G)**: Observed in step 1, where G cards were in the left half and moved to the right.
- **K3 (B)**: Observed in steps 3 and 5, where B cards were split and moved to the left.

## Unresolved Cases
- **K1 (R) Both_RIGHT**: No explicit case observed for R cards in the right half. 
- **K2 (G) Both_RIGHT**: No explicit case observed for G cards in the right half. 
- **K3 (B) Both_RIGHT**: No explicit case observed for B cards in the right half.

## Evidence
- **Trajectory H14**: 
  - Step 1 (K2): G cards (positions 2/3 → 3/4) → Both_LEFT → moved to right.
  - Step 2 (K1): R cards (positions 1/6 → 2/6) → Split → left R moved right, right R stayed.
  - Step 3 (K3): B cards (positions 3/5 → 2/4) → Split → both moved left.
  - Step 4 (K1): R cards (positions 2/6 → 2/5) → Split → right R moved left.
  - Step 5 (K3): B cards (positions 4/5 → 4/6) → Both_RIGHT → moved to left (but this contradicts the rule; unresolved).
```
