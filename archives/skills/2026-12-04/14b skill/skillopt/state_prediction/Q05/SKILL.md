

## Position Verification Rule
Before selecting a key, explicitly verify the positions of both cards of the selected color. Classify them as BOTH_LEFT (positions 1-3), BOTH_RIGHT (positions 4-6), or SPLIT (one in each half) to determine the correct rearrangement rule.

## Consistent Rule Application
Once the case (BOTH_LEFT/BOTH_RIGHT/SPLIT) is determined for a key, apply the same rearrangement rule every time that key and case combination is used. This rule is fixed per instance and must be applied without deviation.

## Color-Key Association
Always use K1 for blue (B), K2 for red (R), and K3 for green (G) based on the inspection_colors map to manipulate cards of the corresponding color.

## Key-Specific Rearrangement Rules
When using a key, apply these rules based on the card distribution:
- **K1 (Blue)**
  - BOTH_LEFT: Swap positions 1 and 3
  - BOTH_RIGHT: Swap positions 4 and 6
  - SPLIT: Move left card to position 4, right card to position 2
- **K2 (Red)**
  - BOTH_LEFT: Rotate left half (positions 1-3) rightward
  - BOTH_RIGHT: Rotate right half (positions 4-6) leftward
  - SPLIT: Move left card to position 5, right card to position 3
- **K3 (Green)**
  - BOTH_LEFT: Reverse order of positions 1-3
  - BOTH_RIGHT: Reverse order of positions 4-6
  - SPLIT: Move left card to position 6, right card to position 1
