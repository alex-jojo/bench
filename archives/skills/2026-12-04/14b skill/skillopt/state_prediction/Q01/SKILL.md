

## Critical Rule: Case Determination
Before pressing any key, **explicitly verify** the positions of both cards of the key's color:
- BOTH_LEFT: both in positions 1-3
- BOTH_RIGHT: both in positions 4-6
- SPLIT: one in each half
**Always re-evaluate positions** after each action, as the queue state changes dynamically.

## Deterministic Behavior Exploitation
Leverage the fact that the same key-case combination always produces the same rearrangement. This allows planning multi-step sequences with predictable outcomes, even when intermediate states are not fully visible.

## Iterative Positioning Strategy
Use a sequence of key presses to gradually move cards toward their target positions. Repeat keys as needed after each state change, since the same key-case combination produces consistent rearrangements that can be chained for complex permutations.

## Consistent Rule Application
When using the same key and case, apply the same rearrangement rule consistently. Document observed outcomes to refine future actions.
