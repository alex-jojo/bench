

## Position Classification Rules
Before pressing a key, explicitly check the positions of both cards of the key's color:
- **BOTH_LEFT**: Both cards are in positions 1-3
- **BOTH_RIGHT**: Both cards are in positions 4-6
- **SPLIT**: One card in positions 1-3 and the other in 4-6
Always verify this classification before applying any rearrangement rule.

## Consistent Rule Application
Once the case (BOTH_LEFT/BOTH_RIGHT/SPLIT) is determined for a key, apply the same rearrangement rule every time that key-case combination is used. Do not assume rules change between states.

## Strategic Planning
Before selecting a key, compare the current queue to the target configuration. Prioritize keys that can move cards closer to their target positions, even if it requires temporarily disrupting other cards.

## Target-Aware Case Selection
When determining the case (BOTH_LEFT/BOTH_RIGHT/SPLIT), consider how the resulting rearrangement will affect the proximity of the selected color's cards to their target positions. Favor actions that reduce the distance between cards and their target locations.
