---
name: q07-next-state
description: Predict the complete state after one action.
---
# Transition rules

## K1 (Blue) rearrangement
- **BOTH_LEFT**: Both cards shift right within the left half (positions 1-3). Example: positions 1/2 → 2/3 (Q07/H10, H18).
- **BOTH_RIGHT**: Left card moves to the left half (position 2), right card remains. Example: positions 4/6 → 2/6 (Q07/H10).
- **SPLIT**: Left card moves to the right half (position 5), right card remains. Example: positions 3/6 → 5/6 (Q07/H16).

## K2 (Red) rearrangement
- **BOTH_LEFT**: Left card moves to the right half (position 5), right card remains. Example: positions 1/3 → 5/3 (Q07/H15).
- **BOTH_RIGHT**: Left card moves left to position 3, right card moves left to position 4. Example: positions 4/5 → 3/4 (Q07/H12).
- **SPLIT**: Left card shifts right in left half, right card shifts right in right half. Example: positions 1/5 → 2/5 (Q07/H11).

## K3 (Green) rearrangement
- **BOTH_LEFT**: Right card moves to position 6, left card remains. Example: positions 1/2 → 1/6 (Q07/H19).
- **BOTH_RIGHT**: Right card moves to position 4, left card remains. Example: positions 5/6 → 4/5 (Q07/H19).
- **SPLIT**: Right card moves to position 3. Example: positions 1/6 → 1/3 (Q07/H19). *Unresolved*: Conflicting evidence in Q07/H20 where split right card moved to 6.

## Key observations
- **K3 SPLIT inconsistency**: Q07/H20 shows right card moving to 6, contradicting the general rule. This may depend on split positions (e.g., split within right half vs. across halves).
- **K1 split behavior**: Confirmed as left card moving to right half (Q07/H16), overriding earlier swap claims in Q07/H03.
- **K2 split consistency**: Left/right shifts within halves (Q07/H11, H12, H17) are robust despite some conflicting data.
