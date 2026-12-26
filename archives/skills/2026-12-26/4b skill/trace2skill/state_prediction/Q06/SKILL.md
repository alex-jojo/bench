---
name: q06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Branch Validation
- Confirm both target cards are in required half (left/right/split) for chosen branch. Violations indicate incorrect branch selection.
- A valid no-op (unchanged queue) still costs one action; track such cases to avoid budget exhaustion.

### Color Position Verification
Identify both cards of inspected color (inspection_colors: K1: G, K2: B, K3: R). Use:
- BOTH_LEFT: Both in positions 1-3
- BOTH_RIGHT: Both in 4-6
- SPLIT: One in each half

### Rule Enforcement
- **BOTH_LEFT**: Swap left-half cards (positions 1-3)
- **BOTH_RIGHT**: Swap right-half cards (positions 4-6)
- **SPLIT**: Swap cards across middle (positions 3 and 4)
- DO NOT move cards to end unless explicitly required.

### Key-Color Mapping
- K1: Green (G)
- K2: Blue (B)
- K3: Red (R)

### Branch Determination
For each key:
- K1 (G): BOTH_LEFT if both in 1-3; BOTH_RIGHT if both in 4-6; SPLIT otherwise
- K2 (B): Same logic as K1
- K3 (R): Same logic as K1

### Key Sequence
Apply keys in order: K2 → K1 → K2 → K1 → K3. Use iterative targeting to align colors into correct halves.

### Action Effects
- BOTH_LEFT: Swap positions 1→5 and 2→6 in first/second steps
- BOTH_RIGHT: Swap 4→6 and 3→5 in third/fourth steps
- SPLIT: Swap left card with right card in same half
