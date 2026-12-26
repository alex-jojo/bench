---
name: q03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Specific Rearrangement Rules
- **K1 (G)**: 
  - **SPLIT**: Swap split cards between halves (e.g., position 3 ↔ 4). Ensure one G remains in each half.
  - **BOTH_LEFT/BOTH_RIGHT**: Move cards strictly within half (left: 1-3, right: 4-6). 
- **K2 (R)**: 
  - **BOTH_LEFT**: Swap R cards within left half (positions 1-3). 
  - **BOTH_RIGHT**: Swap R cards within right half (positions 4-6). 
- **K3 (B)**: 
  - **BOTH_RIGHT**: Move both B cards to left half (positions 1-3) via swaps. 
  - **SPLIT**: Swap split cards between halves while maintaining one B in each half.

### Color Distribution Cases
1. **BOTH_LEFT**: Both cards in positions 1–3. Move to positions 2–4 to centralize (e.g., K2/R in H05).
2. **BOTH_RIGHT**: Both cards in positions 4–6. Apply key to shift left (e.g., K2/R in H05).
3. **SPLIT**: One card in 1–3, one in 4–6. Prioritize moving the left card to position 3 first (e.g., K1/G in H05).

### Key Prioritization
Use keys in this sequence: **K3 (B)** → **K2 (R)** → **K1 (G)** or reverse order (**K1** → **K2** → **K3**) based on task complexity. Reuse keys across cases while maintaining this priority.

### Deterministic Swaps
Apply consistent swaps based on distribution type:
- K3/B swaps positions 3↔5 in BOTH_LEFT
- K2/R swaps 2↔6 in BOTH_RIGHT
- K1/G prioritizes left-card movement in SPLIT cases

### Pre-action Verification
1. Confirm inspected color’s card positions (split/both-left/both-right)
2. Check alignment with goal configuration
3. Execute actions that move cards closer to target state

### No-op Prevention
Always verify actions alter the queue: if before/after states match, retry with different key/case. Prioritize steps that change card positions.

### Iterative Strategy
1. Identify color case (BOTH_LEFT/SPLIT/BOTH_RIGHT) before acting.
2. Apply deterministic swaps for precise alignment.
3. Reuse keys in prioritized order for incremental progress.
4. Target critical card movement (e.g., swap 1↔5 for G14 in BOTH_LEFT).
