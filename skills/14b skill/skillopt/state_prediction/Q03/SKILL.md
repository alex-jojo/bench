

## Key Rearrangement Rules

### K1 (G color)
- **BOTH_LEFT**: Source order [3, 2, 1, 4, 5, 6] (swap positions 1-3, keep 4-6)
- **SPLIT**: Source order [1, 3, 4, 5, 6, 2] (move left G to position 2, right G to position 6)
- **BOTH_RIGHT**: Source order [1, 3, 4, 5, 6, 2] (move position 2 to end, swap 3-4)

### K2 (R color)
- **BOTH_LEFT**: Source order [6, 1, 2, 3, 4, 5] (move position 6 to front)
- **SPLIT**: Source order [1, 6, 3, 4, 5, 2] (move position 6 to position 2)
- **BOTH_RIGHT**: Source order [1, 3, 4, 5, 6, 2] (move position 2 to end, swap 3-4)

### K3 (B color)
- **BOTH_LEFT**: Source order [1, 2, 5, 4, 3, 6] (swap positions 3-5)
- **SPLIT**: Source order [2, 3, 4, 5, 6, 1] (rotate left by one)
- **BOTH_RIGHT**: Source order [1, 4, 3, 2, 5, 6] (swap positions 2-4)
