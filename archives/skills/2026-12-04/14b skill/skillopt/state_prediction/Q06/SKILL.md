

## Key-Color Position Analysis
Before pressing any key, explicitly verify the positions of both cards of the key's color:
- If both are in positions 1-3 → **BOTH_LEFT**
- If both are in positions 4-6 → **BOTH_RIGHT**
- If split between halves → **SPLIT**
This determines the applicable rearrangement rule for the key.

## Consistent Rearrangement Rules
Each key-color combination has a fixed rearrangement rule based on position state:
- **K1 (G)**: BOTH_LEFT → swap positions 1-2; BOTH_RIGHT → swap 5-6; SPLIT → move left card to position 4
- **K2 (B)**: BOTH_LEFT → rotate left (1→2→3→1); BOTH_RIGHT → rotate right (4→5→6→4); SPLIT → swap across halves
- **K3 (R)**: BOTH_LEFT → reverse order; BOTH_RIGHT → reverse order; SPLIT → move right card to position 3

## Color-Targeted Queue Manipulation
Use the inspection_colors map to determine which color each key operates on. For each key press, first identify both cards of the target color and their positions.

## Rule Consistency Across States
Within a single task instance, the same key and case (e.g., K2+BOTH_LEFT) will always apply the same rearrangement rule, regardless of intermediate queue states.
