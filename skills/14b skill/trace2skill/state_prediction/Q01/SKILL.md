---
name: q01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


## Verify Both Cards' Positions Post-Action
After executing any action involving a color pair (R/B/G), explicitly check that both cards of the inspected color meet the target configuration. For example, if moving one B card, confirm the other B card's position aligns with the goal state. This ensures no partial progress is mistaken for completion.


## Validate Actions Against Goal Progress
After every action, explicitly check if the move brings any card closer to its goal position. If not, revert or choose an alternative action. This prevents back-and-forth swaps that consume actions without progress.


## Handle Split Cases by Prioritizing Goal Proximity
In SPLIT scenarios (one target card in each half), move the card that is closer to its goal position. For example, if B30 (goal position 2) is in position 5 and B97 is in position 3, prioritize moving B30 leftward rather than B97 rightward.


## Avoid Redundant Swaps in BOTH_LEFT Cases
When both target cards are in the left half (positions 1-3), swapping them wastes actions unless it directly advances the goal. Instead, prioritize moving non-target cards or applying rules that position goal cards closer to their required locations.


## Key-Specific Configuration Checks

Before pressing a key, determine the configuration of its inspected color:
1. **Split**: One card in left half (positions 1-3), one in right half (4-6)
2. **BOTH_LEFT**: Both cards in positions 1-3
3. **BOTH_RIGHT**: Both cards in positions 4-6

Apply the corresponding rule from the table above. For example:
- K2 (B) SPLIT: Swap the split B cards
- K1 (R) SPLIT: Swap the split R cards
- K3 (G) SPLIT: Move rightmost G to end

**Critical Check**: Only perform an action if it advances the goal. For example, avoid swapping R cards when one is already correctly positioned.


## Key-Specific Rearrangement Rules

Apply these rules based on the key's inspected color and branch state:

- **K1 (Red)**
  - **BOTH_LEFT**: Swap the two red cards in positions 1-3 (e.g., R43 and R47 in positions 1-2 → [R47, R43, ...])
  - **BOTH_RIGHT**: Swap the two red cards in positions 4-6 (e.g., R54 and R84 in positions 4-5 → [R84, R54, ...])
  - **SPLIT**: Swap the two split red cards (e.g., R91 in position 3 swaps with R92 in position 4)

- **K2 (Blue)**
  - **BOTH_LEFT**: Swap the two blue cards in positions 1-3 (e.g., B36 and B90 in positions 2-3 → [B90, B36, ...])
  - **BOTH_RIGHT**: Move the leftmost blue card in positions 4-5 to the front (e.g., B90 at position 4 → new position 1)
  - **SPLIT**: Swap the two split blue cards (e.g., B38 in position 2 swaps with B67 in position 5)

- **K3 (Green)**
  - **BOTH_LEFT**: Swap the two green cards in positions 1-3 (e.g., G67 and G13 in positions 1-2 → [G13, G67, ...])
  - **BOTH_RIGHT**: Swap the two green cards in positions 4-6 (e.g., G54 and G84 in positions 5-6 → [G84, G54, ...])
  - **SPLIT**: Move the rightmost green card in positions 4-6 to the end (e.g., G13 in position 4 → position 6)

> Always apply the exact rule for the key's color and branch type. The same key+branch combination must produce identical rearrangements across all instances.
