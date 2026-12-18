

## Rule: Position State Detection
- BOTH_LEFT: Both cards in positions 1-3
- BOTH_RIGHT: Both cards in positions 4-6
- SPLIT: One card in 1-3, one in 4-6

## Rule: Action Validation
- Each press must: (1) Identify both cards of the key's color (2) Apply specific rearrangement based on positions (3) Maintain six-card queue (4) Not exceed budget

## Rearrangement Rules

- **K1 (R):**
  - BOTH_LEFT: Move to positions 1 and 2 (front)
  - BOTH_RIGHT: Move to positions 1 and 2 (front)
  - SPLIT: Swap to positions 1 and 6

- **K2 (B):**
  - BOTH_LEFT/BOTH_RIGHT: Move to positions 1 and 2 (front)
  - SPLIT: Swap to positions 1 and 6

- **K3 (G):**
  - BOTH_LEFT/BOTH_RIGHT: Move to positions 1 and 2 (front)
  - SPLIT: Swap to positions 1 and 6

## Exception: K1 (Red) BOTH_LEFT
When both R cards are in positions 1-3, they are swapped with front positions (1 and 2) rather than moved to positions 4 and 5 as previously described.
