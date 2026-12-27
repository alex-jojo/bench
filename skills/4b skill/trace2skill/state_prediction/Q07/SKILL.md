---
name: q07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Branch Determination
For each key (K1-K3):
- Identify the two cards of the inspected color
- Check their positions:
   - BOTH_LEFT if both in positions 1-3
   - BOTH_RIGHT if both in positions 4-6
   - SPLIT if one in each half

### Key-Rule Mapping
K1 (B): SPLIT → swap between halves; BOTH_LEFT/BOTH_RIGHT → swap within halves
K2 (R): SPLIT → swap between halves; BOTH_LEFT/BOTH_RIGHT → swap within halves
K3 (G): SPLIT → swap between halves; BOTH_LEFT/BOTH_RIGHT → swap within halves

### Rearrangement Rules
- ALWAYS swap only the two inspected color cards
- BOTH_LEFT: swap B/R/G cards within positions 1-3
- BOTH_RIGHT: swap B/R/G cards within positions 4-6
- SPLIT: swap B/R/G cards across halves (position 1-3 with 4-6)

### Verification Checklist
1. Confirm card positions before action
2. Apply branch rule based on positions
3. Execute rearrangement per key-branch mapping
4. Validate new state matches expected transitions
5. Ensure queue remains 6 distinct cards

### Key Consistency Rule
When using the same key and branch, apply the same rearrangement rule across all steps.

### Key-specific transitions

- **K1 (B)**: Swap B cards in positions 1-3 (BOTH_LEFT), 4-6 (BOTH_RIGHT), or split (SPLIT).
- **K2 (R)**: Swap R cards in positions 1-3 (BOTH_LEFT), 4-6 (BOTH_RIGHT), or split (SPLIT).
- **K3 (G)**: Swap G cards in positions 1-3 (BOTH_LEFT), 4-6 (BOTH_RIGHT), or split (SPLIT). If split, move left card to right half and right card to left half.

### Validation checklist
1. Confirm color matches key (K1=B, K2=R, K3=G)
2. Identify card positions based on branch (BOTH_LEFT/BOTH_RIGHT/SPLIT)
3. Swap cards in the same half if branch is BOTH_LEFT/BOTH_RIGHT
4. Swap split cards across halves if branch is SPLIT
5. Verify queue remains 6 distinct cards
