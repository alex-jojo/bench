

### Rearrangement Rules

**Condition:** Before pressing key, identify both cards of its color.

**Decision:**
- If both in positions 1-3 (left): `BOTH_LEFT` (swap to left half)
- If both in positions 4-6 (right): `BOTH_RIGHT` (swap to right half)
- If split (one in each half): `SPLIT` (swap to left/right halves)

**Effect:**
- `BOTH_LEFT`: Move both cards to left half (positions 1-3), preserving original order.
- `BOTH_RIGHT`: Move both cards to right half (positions 4-6), preserving original order.
- `SPLIT`: Swap cards between left and right halves.

### Color-Specific Rules

**For K1/G:**
- If both in left: `BOTH_LEFT`
- If both in right: `BOTH_RIGHT`
- If split: `SPLIT`

**For K2/B:**
- If both in left: `BOTH_LEFT`
- If both in right: `BOTH_RIGHT`
- If split: `SPLIT`

**For K3/R:**
- If both in left: `BOTH_LEFT`
- If both in right: `BOTH_RIGHT`
- If split: `SPLIT`

### Position Validation

**Condition:** After rearrangement, verify card positions match rule:
- `BOTH_LEFT`: Both cards in positions 1-3
- `BOTH_RIGHT`: Both cards in positions 4-6
- `SPLIT`: One card in 1-3, one in 4-6

**Effect:** If invalid, reject action and deduct budget.
