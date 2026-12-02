

## Key-Color Associations
Always use K1 for Green, K2 for Red, and K3 for Blue cards based on the inspection_colors map.

## Position Analysis Rule
Before pressing any key, explicitly identify both cards of the color assigned to that key. Determine their positions as:
- **BOTH_LEFT**: both in positions 1-3
- **BOTH_RIGHT**: both in positions 4-6
- **SPLIT**: one in 1-3 and one in 4-6

## Rule Consistency Principle
For any key and case (BOTH_LEFT/BOTH_RIGHT/SPLIT), apply the exact same rearrangement rule every time that combination occurs. This rule is fixed for the task instance and must be consistently applied.

## Rearrangement Rules
Each key-color combination has a fixed rearrangement effect based on the cards' positions. Apply the same rule consistently for the same key and case.
