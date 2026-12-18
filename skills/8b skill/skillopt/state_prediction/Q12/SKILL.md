

## Key Rearrangement Rules

### K1 (B)
- BOTH_LEFT (1-3): move to 2 and 3
- BOTH_RIGHT (4-6): move to 1 and 5
- SPLIT: left card → 1, right card → 5

### K2 (G)
- BOTH_LEFT (1-3): move to 2 and 3
- BOTH_RIGHT (4-6): move to 1 and 4
- SPLIT: left card → 1, right card → 5

### K3 (R)
- BOTH_LEFT (1-3): move to 1 and 2
- BOTH_RIGHT (4-6): move to 5 and 6
- SPLIT: left card → 1, right card → 6

## Execution Order
K3 (R) → K2 (G) → K1 (B) → K2 (G) to achieve goal state

## Dependencies
- For each key press: identify color's card positions as BOTH_LEFT/BOTH_RIGHT/SPLIT
- Apply movement rules based on color and position state
- Maintain queue order for non-target cards

## State Transitions
When applying key `K`:
1. Locate both cards of color `K`
2. Apply:
   - BOTH_LEFT → move to right half (positions 4-6)
   - BOTH_RIGHT → move to left half (positions 1-3)
   - SPLIT → swap left card to 1 and right card to 5 (or 6, per color)
3. Preserve other cards' order
