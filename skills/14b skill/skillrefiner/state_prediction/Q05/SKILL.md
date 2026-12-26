---
name: q05-next-state
description: Predict the complete state after one action.
---
## Transition rules

### Key-specific rules

#### K1 (B)
- **BOTH_RIGHT**: Move the first B in positions 4-6 to front (e.g., H04, H11).
- **SPLIT**: Left rotation of the queue (positions 2,3,4,5,6,1) when split positions are 1 and 4 (H03, H07). Other split positions (e.g., 2-5, 3-6) show inconsistent effects (H14), unresolved.

#### K2 (R)
- **BOTH_LEFT**: Swap positions 1-2 with 5-6 (H02, H10).
- **BOTH_RIGHT**: Swap positions 2 and 4 (H06, H10).
- **SPLIT**: Swap positions 2 and 5 (H03, H04, H08). Exception: when split positions are 3-6, G cards may swap instead of R cards (H14 step 5), unresolved.

#### K3 (G)
- **BOTH_RIGHT**: Move the first G in positions 4-6 to front (H09, H18).
- **SPLIT**: If G cards are in positions 1 and 5, swap to positions 1 and 2 (H18). If split in positions 4-6, move left G to front and right G to position 3 (H04). Other split positions show inconsistent effects (H12, H16), unresolved.
- **BOTH_LEFT**: Effects vary (H15, H16). When G cards are in positions 2-3, move left G to position 6 (H15). When in positions 1-2, swap to front positions (H15). Unresolved due to conflicting outcomes.

## Unresolved Conflicts
- K1 (SPLIT): Inconsistent effects when split positions are not 1-4 (H14).
- K2 (SPLIT): Exception when split positions are 3-6 (H14 step 5).
- K3 (SPLIT/BOTH_LEFT): Effects depend on split positions and card locations (H12, H16).