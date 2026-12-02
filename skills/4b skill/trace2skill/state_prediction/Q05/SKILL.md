---
name: q05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Mapping
Use K1 for Blue (B), K2 for Red (R), and K3 for Green (G). Incorrect key selection leads to wrong card pairs.

### Case Determination
- **BOTH_LEFT**: Both cards in positions 1-3
- **BOTH_RIGHT**: Both cards in positions 4-6
- **SPLIT**: One card in each half

### Rearrangement Rules
- **BOTH_LEFT**: Swap adjacent cards in positions 1-3 while preserving relative order
- **BOTH_RIGHT**: Swap adjacent cards in positions 4-6 while preserving relative order
- **SPLIT**: Swap cards to ensure one in each half (e.g., G4 (pos3) with G33 (pos4))

### Sequential Key Order
Press K1 → K2 → K3 in sequence for guaranteed progress.

### Pre-Press Check
1. Identify both cards of the target color
2. Determine case (BOTH_LEFT/BOTH_RIGHT/SPLIT)
3. Select key based on case

### Validation
After action:
1. Only inspected color cards are moved
2. Rearrangement follows case-specific rules
3. All other cards remain in original positions

### Do Not
- Use keys for colors not in inspection_colors
- Assume card positions remain unchanged after press
- Skip position checks for target colors

### Split-to-Consolidate
If split, press key again to move cards toward target half (left for R/B, right for G)

### Iterative Application
Repeat key presses for same color until cards align. Check queue state after each press
