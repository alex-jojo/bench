

## Rule: K1 (G) Rearrangement
- If both G cards are in positions 1-3 (BOTH_LEFT): move to positions 4-6 in reversed order (e.g., position 1→5, 2→4)
- If both G cards are in positions 4-6 (BOTH_RIGHT): move to positions 1-3 in reversed order (e.g., position 4→2, 5→1)
- If split (one in 1-3, one in 4-6): move left card to position 1 and right card to position 3 (observed in H19, H11)

## Rule: K2 (R) Rearrangement
- If both R cards are in positions 1-3 (BOTH_LEFT): move to positions 4-6 in reversed order (e.g., position 1→5, 2→4)
- If both R cards are in positions 4-6 (BOTH_RIGHT): move left card to position 4 and right card to position 6 (observed in H14)
- If split (one in 1-3, one in 4-6): move left card to position 1 and right card to position 3 (observed in H14)

## Rule: K3 (B) Rearrangement
- If both B cards are in positions 1-3 (BOTH_LEFT): move to positions 4-6 in reversed order (e.g., position 1→5, 2→4)
- If both B cards are in positions 4-6 (BOTH_RIGHT): move to positions 1-3 in reversed order (e.g., position 4→2, 5→1)
- If split (one in 1-3, one in 4-6): move left card to position 2 and right card to position 5 (observed in H04, H14)

## Rule: Split Detection
- Check if both cards of the key's color are in positions 1-3 (BOTH_LEFT), 4-6 (BOTH_RIGHT), or split (one in each half) before applying rearrangement
