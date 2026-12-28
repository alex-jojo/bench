

### Rule: Color Matching
Before each press:
- Find both cards of the key's color
- Apply rearrangement rule based on their positions
- If no cards found, reject the action

### Rule: BOTH_LEFT
If both cards of the key's color are in positions 1-3:
- Swap them to the left end
- Default: no change if already in correct order

### Rule: BOTH_RIGHT
If both cards of the key's color are in positions 4-6:
- Swap them to the right end
- Default: no change if already in correct order

### Rule: SPLIT
If one card of the key's color is in left half and one in right:
- Move left card to left end and right card to right end
- Resulting labels: one card in each half
- Default: no change if already in correct order
