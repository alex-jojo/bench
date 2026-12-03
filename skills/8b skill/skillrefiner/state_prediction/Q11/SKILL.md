q11-next-state

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color-specific movement rules:
- **K1 (R)**: Moves both cards to the left half if in BOTH_RIGHT or SPLIT; no action if BOTH_LEFT
- **K2 (G)**: Moves both cards to the right half if in BOTH_LEFT or SPLIT; no action if BOTH_RIGHT
- **K3 (B)**: Moves both cards to the opposite half if in BOTH_LEFT/BOTH_RIGHT; splits cards in SPLIT positions

### Split-case behavior:
- When SPLIT, pressing a key aligns both cards in the same half (left or right) based on current state
- Avoid assuming split actions always move left card to left half/right card to right half

### State transitions:
- BOTH_LEFT → press key → BOTH_RIGHT or SPLIT
- BOTH_RIGHT → press key → BOTH_LEFT or SPLIT
- SPLIT → press key → BOTH_LEFT or BOTH_RIGHT

### Key restrictions:
- Do not use K2 in split configurations due to inconsistent behavior
- K3's split-case movement must ensure both cards align in same half
- K1's BOTH_LEFT state requires no action