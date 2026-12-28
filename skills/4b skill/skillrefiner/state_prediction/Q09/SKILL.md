---
name: q09-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (R)
- **BOTH_LEFT**: Move right card to end (e.g., R6→6 in H06, R63→6 in H12)
- **BOTH_RIGHT**: Move both to left (e.g., R cards in H13, H02)
- **SPLIT**: Swap cards (e.g., R13↔R65 in H06, R22↔R63 in H14)

### K2 (B)
- **BOTH_LEFT**: Move both to right (e.g., B cards in H02, H13)
- **BOTH_RIGHT**: Leave queue unchanged (e.g., B57/B76 in H06, H19)
- **SPLIT**: Swap cards (e.g., B57↔B76 in H06, B39↔B72 in H14)

### K3 (G)
- **BOTH_LEFT**: Move right card to end (e.g., G cards in H12, H06)
- **BOTH_RIGHT**: Move right card to left (e.g., G5→2 in H06, G86→2 in H14)
- **SPLIT**: Move right card to left half (e.g., G5→4 in H12, G94→1 in H14; **unresolved** due to inconsistent movement in H14 and H12)

## Key observations
- **H06**: K2 BOTH_RIGHT leaves queue unchanged (supports rule)
- **H19**: K2 BOTH_RIGHT leaves queue unchanged (supports rule)
- **H14**: K3 SPLIT moves right card to left half (supports rule)
- **H12**: K3 SPLIT shows inconsistent movement (conflict in H14 and H12)
- **H20**: K2 BOTH_RIGHT causes indirect changes (conflict with rule)

