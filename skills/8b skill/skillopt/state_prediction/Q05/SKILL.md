

## Color Rearrangement Rules

### Key-specific Position Swaps

- **K1 (B)**:
  - If both cards are in positions 1-3 (BOTH_LEFT): Move second card to position 6, first card to position 3.
  - If both cards are in positions 4-6 (BOTH_RIGHT): Move first card to position 1.
  - If split (one in 1-3, one in 4-6): Move left card to position 3, right card to position 6.

- **K2 (R)**:
  - If both cards are in positions 1-3 (BOTH_LEFT): Move second card to position 6, first card to position 4.
  - If both cards are in positions 4-6 (BOTH_RIGHT): Move first card to position 3.
  - If split: Move left card to position 2, right card to position 5.

- **K3 (G)**:
  - If both cards are in positions 1-3 (BOTH_LEFT): Move second card to position 6, first card to position 3.
  - If both cards are in positions 4-6 (BOTH_RIGHT): Move first card to position 1.
  - If split: Move left card to position 3, right card to position 4.

### State Transition Logic
1. Before each press, identify both cards of the key's color
2. Determine state: BOTH_LEFT (1-3), BOTH_RIGHT (4-6), or SPLIT (one in each half)
3. Apply corresponding rearrangement rule for the key and state

### Position Detection
- BOTH_LEFT: Both cards in positions 1-3
- BOTH_RIGHT: Both cards in positions 4-6
- SPLIT: One card in 1-3, one in 4-6

## Rule: K1 (B) BOTH_RIGHT
When both B cards are in positions 4-6, move the left B card to position 1. Example: [B40, G80, G57, R63, R74, B44] → [B40, G80, G57, R63, R74, B44] (B40 moved to 1).

## Rule: K2 (R) SPLIT
When R cards are split (one in 1-3, one in 4-6), move left R to position 2 and right R to position 5. Example: [R63, R74] → [R63, R74] (R63 to 2, R74 to 5).

## Rule: K3 (G) SPLIT
When G cards are split (one in 1-3, one in 4-6), move left G to position 3 and right G to position 4. Example: [G57, G80] → [G57, G80] (G57 to 3, G80 to 4).
