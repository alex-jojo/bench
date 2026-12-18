

## Key Rearrangement Rules

### K1 (R)
- **BOTH_LEFT**: Move both cards to positions 1 and 2 (e.g., R19 → 1, R92 → 2)
- **BOTH_RIGHT**: Move both cards to positions 4 and 5
- **SPLIT**: Move left R to position 1, leave right R in original position

### K2 (G)
- **BOTH_LEFT**: Move both cards to positions 1 and 2 (e.g., G65 → 1, G1 → 2)
- **BOTH_RIGHT**: Move both cards to positions 4 and 5
- **SPLIT**: Move left G to position 3, right G to position 4

### K3 (B)
- **BOTH_LEFT**: Move both cards to positions 4 and 5
- **BOTH_RIGHT**: Move both cards to positions 5 and 6
- **SPLIT**: Move left B to position 3, right B to position 5

## Action Type Selection

For key K1 (R): 
- If both R cards are in positions 1-3: use BOTH_LEFT
- If both R cards are in positions 4-6: use BOTH_RIGHT
- If R cards are split (one in 1-3, one in 4-6): use SPLIT

For key K2 (G): 
- If both G cards are in positions 1-3: use BOTH_LEFT
- If both G cards are in positions 4-6: use BOTH_RIGHT
- If G cards are split (one in 1-3, one in 4-6): use SPLIT

For key K3 (B): 
- If both B cards are in positions 1-3: use BOTH_LEFT
- If both B cards are in positions 4-6: use BOTH_RIGHT
- If B cards are split (one in 1-3, one in 4-6): use SPLIT

## Key Order Priority
- Split configurations: K2 (G) → K3 (B) → K1 (R)
- Both-left configurations: K3 (B) → K2 (G) → K1 (R)
