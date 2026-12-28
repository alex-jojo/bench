

### Rule: Key Color Swap
If both cards of the key's color are in positions 1-3 (BOTH_LEFT), swap them. If both in 4-6 (BOTH_RIGHT), swap them. If split (one in each half), swap them. This action changes the queue's order directly.

### Dependency: Key Action
Operation: find_color_cards
Input: key color
Output: card positions
Acceptance: both cards in 1-3 → BOTH_LEFT, both in 4-6 → BOTH_RIGHT, split → SPLIT

### State Transition: K3 Split
Action: swap_split
Prior: B cards at positions 2 and 5
New: B cards at positions 1 and 5
Unchanged: other cards

### State Transition: K1 Right
Action: swap_right_to_left
Prior: G cards at 4 and 6
New: G cards at 1 and 3
Unchanged: other cards

### State Transition: K2 Split
Action: swap_split
Prior: R cards at 2 and 6
New: R cards at 2 and 6
Unchanged: other cards
