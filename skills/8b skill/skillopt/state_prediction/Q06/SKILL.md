

## Key Rearrangement Rules

### K1 (G)
- **BOTH_LEFT**: Move both G cards to positions 4 and 6 (left card to 4, right to 6)
- **BOTH_RIGHT**: Move both G cards to positions 1 and 3 (left card to 1, right to 3)
- **SPLIT**: Move left card to position 1, right card to position 2

### K2 (B)
- **BOTH_LEFT**: Move both B cards to positions 4 and 6 (left card to 4, right to 6)
- **BOTH_RIGHT**: Move left card to position 2, right card to position 5
- **SPLIT**: Move left card to position 2, right card to position 5

### K3 (R)
- **BOTH_LEFT**: Move both R cards to positions 4 and 6 (left card to 4, right to 6)
- **BOTH_RIGHT**: Move left card to position 2, right card to position 5
- **SPLIT**: Move left card to position 4, right card to position 6

Ordered decisions: When using K1 (G), if both G cards are in positions 1-3, move them to positions 4-6. If both in 4-6, move to 1-3. If split, swap their halves. Precedence: G cards must be identified first.

Selection: Choose K1, K2, or K3 based on target color. For K1 (G), include when G cards are in left/right halves or split. Quantity: Exactly two G cards required.

Dependencies: Operation 'move_color' requires identifying both cards of the selected color. Outputs are new queue states. Acceptance: Cards must be in valid positions (1-3 or 4-6) for rearrangement.

State transitions: Action 'press_key' affects positions 1-6. Prior values are swapped between halves. New values place cards in opposite halves. Unchanged: Other cards remain in their original positions.
