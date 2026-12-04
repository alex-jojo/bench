

## Case Determination Protocol
Before selecting a key, identify both cards of the color assigned to that key. Determine their positions:
- **BOTH_LEFT**: both in positions 1-3
- **BOTH_RIGHT**: both in positions 4-6
- **SPLIT**: one in 1-3 and one in 4-6
Always use this classification to select the appropriate action.

## Rearrangement Rules by Case
When pressing a key:
- **BOTH_LEFT**: Swap the two cards to positions 1 and 2
- **BOTH_RIGHT**: Swap the two cards to positions 5 and 6
- **SPLIT**: Move the left card to position 4 and the right card to position 3

## Rule Consistency Constraint
Once a key-case combination (e.g., K3+BOTH_LEFT) is identified, apply the same rearrangement rule every time that exact combination occurs. The same key-case pair must produce identical queue transformations across all states.

## State Tracking Requirement
After each action, immediately update the positions of all color pairs in the queue. This ensures accurate case determination for subsequent steps and maintains consistency with the rule constraints.
