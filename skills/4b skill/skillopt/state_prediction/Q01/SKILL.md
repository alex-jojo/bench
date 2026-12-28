

If both cards of the key's color are in positions 1 through 3:
  - For K1 and K2: swap them.
  - For K3: move the left card to the end.

If both cards of the key's color are in positions 4 through 6:
  - For K1 and K2: swap them.
  - For K3: move the right card to the end.

If the two cards are split (one in 1-3, one in 4-6):
  - For all keys: move the right card to the left end.

If key is K1 (R), and both cards are split (one in left half, one in right), move the right card to the left end. [action: move, branch: SPLIT, key: K1]

If key is K2 (B), and both cards are split (one in left half, one in right), move the right card to the left end. [action: move, branch: SPLIT, key: K2]

If key is K3 (G), and both cards are split (one in left half, one in right), move the right card to the left end. [action: move, branch: SPLIT, key: K3]
