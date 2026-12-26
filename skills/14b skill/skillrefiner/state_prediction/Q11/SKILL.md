---
name: q11-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Supported Rules
- **K1 (R) BOTH_RIGHT**: Swap positions 2 ↔ 5 (H06, H20)
- **K2 (G) SPLIT**: Swap positions 4 ↔ 6 (H01, H04, H16)
- **K3 (B) BOTH_LEFT**: Swap positions 1 ↔ 4 (H01, H05, H16, H18)
- **K3 (B) BOTH_RIGHT**: Swap positions 3 ↔ 6 (H01, H13, H20)
- **K2 (G) BOTH_LEFT**: Rotate entire queue left (H08, H12), but conflicts exist (H09, H11)

### Unresolved Branches
- **K1 (R) SPLIT**: Conflicting outcomes (H02, H03, H07, H19)
- **K2 (G) BOTH_LEFT**: Inconsistent swaps (H09, H11)
- **K3 (B) SPLIT**: No consistent rule (H03, H10, H12, H17)

### Key Observations
- K2 (G) SPLIT swaps 4↔6 (H01, H04, H16)
- K3 (B) BOTH_LEFT swaps 1↔4 (H01, H05, H16, H18)
- K3 (B) BOTH_RIGHT swaps 3↔6 (H01, H13, H20)
- K2 (G) BOTH_LEFT rotates entire queue left (H08, H12) but conflicts with H09 (moves first card to end) and H11 (swaps 4↔6)
- K1 (R) SPLIT shows varying effects (H02: rotates left half; H03: moves left R to front; H07: swaps 1↔3; H19: swaps 1↔3 and 4↔6)
- K3 (B) SPLIT has no consistent rule (H03: moves B to 2-3 and shifts position 2; H10: conflicting outcomes; H12: moves B to 6; H17: moves B to 6)
