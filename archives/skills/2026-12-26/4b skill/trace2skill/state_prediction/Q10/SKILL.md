---
name: q10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Mapping
Use K1 for green (G), K2 for blue (B), and K3 for red (R). Always select the key corresponding to the color you want to manipulate.

### Branch Determination
Before pressing a key, assess the branch:
- BOTH_LEFT: Both cards are in positions 1-3
- SPLIT: One card in 1-3, one in 4-6
- BOTH_RIGHT: Both cards in 4-6

### Position Verification
1. For each key (K1-K3), identify the two cards of its inspected color
2. Determine their positions: both left (1-3), both right (4-6), or split (one in each half)
3. Apply the corresponding rearrangement rule (BOTH_LEFT/BOTH_RIGHT/SPLIT)

### Transition Validation
- Compare the observed before/after states with the expected rule outcome
- If the state remains unchanged, recheck the rule application
- For BOTH_RIGHT/SPLIT cases, ensure cards are swapped with matching half cards

### Verification Checklist
- Confirm both cards exist for the color
- Check their positions relative to the branch type
- Validate both cards are moved in the after state

### Key-specific rules

- **K1 (G) in BOTH_LEFT**: Swap the two G cards in positions 1-3
- **K1 (G) in BOTH_RIGHT**: Swap the two G cards in positions 4-6
- **K1 (G) in SPLIT**: Swap G cards between positions 1-3 and 4-6

- **K3 (R) in BOTH_LEFT**: Swap the two R cards in positions 1-3
- **K3 (R) in BOTH_RIGHT**: Swap the two R cards in positions 4-6
- **K3 (R) in SPLIT**: Swap R cards between positions 1-3 and 4-6

### Key Press Order
Press keys in sequence: K1 (G) → K2 (B) → K3 (R) to systematically align cards toward the target state.

### Split Handling
If cards are split (one in each half), use the SPLIT rule to swap them between halves. This enables cross-half transitions.

### Action Sequencing
Perform actions in a fixed order (e.g., K1 → K2 → K3) to build cumulative progress toward the goal state. Use iterative refinement by repeating the same key with different branches to adjust card positions toward the target.


## Reference: Transition Rule Evidence

### Transition Rule Evidence

| Key | Color | Position Case | Expected Action |
|-----|-------|---------------|----------------|
| K1  | G     | BOTH_LEFT     | Swap left G cards |
| K1  | G     | BOTH_RIGHT    | Swap right G cards |
| K1  | G     | SPLIT         | Swap G cards with matching half cards |
| K2  | B     | BOTH_LEFT     | Swap left B cards |
| K2  | B     | BOTH_RIGHT    | Swap right B cards |
| K2  | B     | SPLIT         | Swap B cards with matching half cards |
| K3  | R     | BOTH_LEFT     | Swap left R cards |
| K3  | R     | BOTH_RIGHT    | Swap right R cards |
| K3  | R     | SPLIT         | Swap R cards with matching half cards |