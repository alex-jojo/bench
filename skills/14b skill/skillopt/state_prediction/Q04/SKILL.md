

### General Rule for Branch Detection
- **BOTH_LEFT**: Both inspected cards are in positions 1-3.
- **BOTH_RIGHT**: Both inspected cards are in positions 4-6.
- **SPLIT**: One inspected card is in 1-3, and the other is in 4-6.

**Key Rearrangement Rules**

- **K1**:
  - **BOTH_LEFT** (both red cards in 1-3): `[1,2,3,5,6,4]` (swap positions 4 and 6)
  - **BOTH_RIGHT** (both red cards in 4-6): `[6,2,3,4,5,1]` (move first card to end, second to front)
  - **SPLIT** (one red in 1-3, one in 4-6): `[1,2,4,5,6,3]` (swap positions 3 and 6)

- **K2**:
  - **BOTH_LEFT** (both green cards in 1-3): `[1,4,3,2,5,6]` (swap positions 2 and 4)
  - **BOTH_RIGHT** (both green cards in 4-6): `[6,2,3,1,4,5]` (move first card to end, second to front)
  - **SPLIT** (one green in 1-3, one in 4-6): `[1,2,4,5,6,3]` (swap positions 3 and 6)

- **K3**:
  - **BOTH_LEFT** (both blue cards in 1-3): `[3,1,2,4,5,6]` (swap positions 1 and 3)
  - **BOTH_RIGHT** (both blue cards in 4-6): `[1,3,4,5,6,2]` (swap positions 2 and 6)
  - **SPLIT** (one blue in 1-3, one in 4-6): `[1,2,3,6,5,4]` (swap positions 4 and 6)
