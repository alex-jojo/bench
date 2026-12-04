

## Key-Specific Rearrangement Rules

Each key applies a unique transformation when both cards of its color are in specific positions:

- **K1 (Red)**
  - BOTH_LEFT: Swap first card with third card
  - BOTH_RIGHT: Swap fourth card with sixth card
  - SPLIT: Move left red card to position 4, right red card to position 2

- **K2 (Blue)**
  - BOTH_LEFT: Rotate left half (positions 1-3) rightward
  - BOTH_RIGHT: Rotate right half (positions 4-6) leftward
  - SPLIT: Swap blue cards across the queue midpoint

- **K3 (Green)**
  - BOTH_LEFT: Move both green cards to positions 5 and 6
  - BOTH_RIGHT: Move both green cards to positions 1 and 2
  - SPLIT: Swap green cards with their respective half's first card

## Case Determination Protocol
Before pressing, explicitly check if both target cards are in positions 1-3 (BOTH_LEFT), 4-6 (BOTH_RIGHT), or split. Use this to determine the correct rearrangement case.

## Key-Case Consistency Rule
Always apply the exact same rearrangement rule for a given key and case (BOTH_LEFT/BOTH_RIGHT/SPLIT) throughout the task. The same key-case combination must produce identical queue transformations every time it's used.

## Color Group Positioning Strategy
Always check the positions of both cards for the color associated with the chosen key before pressing. Use BOTH_LEFT, SPLIT, or BOTH_RIGHT to determine the rearrangement rule for that key press.
