

## Key-Specific Rearrangement Rules

For each key-color pair, apply these deterministic rules based on card positions:

- **K1 (G)**:
  - BOTH_LEFT: Move both green cards to positions 1-2
  - BOTH_RIGHT: Move both green cards to positions 5-6
  - SPLIT: Swap left green card to position 4, right green card to position 3

- **K2 (B)**:
  - BOTH_LEFT: Move both blue cards to positions 1-2
  - BOTH_RIGHT: Move both blue cards to positions 5-6
  - SPLIT: Swap left blue card to position 4, right blue card to position 3

- **K3 (R)**:
  - BOTH_LEFT: Move both red cards to positions 1-2
  - BOTH_RIGHT: Move both red cards to positions 5-6
  - SPLIT: Swap left red card to position 4, right red card to position 3

## Case Analysis Protocol
Before pressing any key:
1. Identify both cards of the color assigned to the key
2. Check their positions:
   - BOTH_LEFT if both in positions 1-3
   - BOTH_RIGHT if both in positions 4-6
   - SPLIT if one in each half
3. Use this case to determine the rearrangement rule

## Rule Consistency Principle
Within a single task instance, the same key and case (BOTH_LEFT/BOTH_RIGHT/SPLIT) will always produce the same rearrangement effect. Leverage this consistency to plan multi-step sequences.

## Key Selection Strategy
Always select the key corresponding to the color that needs rearrangement in the target state. For example, if the goal requires blue cards to be in specific positions, prioritize K2 (which inspects blue).
