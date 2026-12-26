

## Key-Color Position Analysis
Before selecting any key, first identify the color associated with that key. Then locate both cards of that color in the queue and determine their positions:
- **BOTH_LEFT**: Both cards in positions 1-3
- **BOTH_RIGHT**: Both cards in positions 4-6
- **SPLIT**: One card in 1-3, one in 4-6

## Rule Consistency Protocol
Once the key and position case are determined, apply the same rearrangement rule every time for that key-case combination. Do not vary the action pattern for identical key-case inputs.

## Rearrangement Rules by Key and Case
For each key, apply the following rules based on the case:
- **K1 (G)**:
  - **BOTH_LEFT**: Swap positions 1 and 2.
  - **BOTH_RIGHT**: Swap positions 5 and 6.
  - **SPLIT**: Move the left G to position 1 and the right G to position 2.
- **K2 (R)**:
  - **BOTH_LEFT**: Swap positions 1 and 3.
  - **BOTH_RIGHT**: Swap positions 4 and 6.
  - **SPLIT**: Move the left R to position 1 and the right R to position 3.
- **K3 (B)**:
  - **BOTH_LEFT**: Swap positions 2 and 3.
  - **BOTH_RIGHT**: Swap positions 4 and 5.
  - **SPLIT**: Move the left B to position 2 and the right B to position 4.

## Target-Aligned Key Selection
Prioritize keys that can directly move cards toward their target positions. For example:
- If a target card is in the left half but needs to be in the right half, select the key for its color and ensure the case is SPLIT or BOTH_RIGHT.
- If a target card is already in the correct half, use the key for its color and apply the case-specific rule to refine its position.
