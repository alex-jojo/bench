---
name: q03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Validation
1. Verify the selected key's assigned color using inspection_colors (K1:G, K2:R, K3:B)
2. Identify both cards of that color in the queue
3. Confirm the action only affects these two cards

### Position-Based Action Rules
- **BOTH_LEFT**: Both target cards in positions 1-3
- **BOTH_RIGHT**: Both target cards in positions 4-6
- **SPLIT**: One card in 1-3, one in 4-6
Apply the corresponding rearrangement rule for the key's color

### Isolation Constraint
Each key's action must exclusively manipulate its assigned color's cards. Do not alter cards of other colors during the action.

### Key-Specific Rearrangement Rules

- **K1 (G):**
  - **BOTH_LEFT**: Swap both G cards within positions 1-3 (e.g., G1 & G2 → G2 & G1)
  - **BOTH_RIGHT**: Move the leftmost G card to position 1
  - **SPLIT**: Move the left-side G card to position 2

- **K2 (R):**
  - **BOTH_LEFT**: Swap both R cards within positions 1-3
  - **BOTH_RIGHT**: Swap the second R card with the first card in the queue
  - **SPLIT**: Move the leftmost R card to position 1 and the rightmost R card to position 6

- **K3 (B):**
  - **BOTH_LEFT**: Swap the first B card with position 1 and the second B card with position 6
  - **BOTH_RIGHT**: Swap both B cards within positions 4-6
  - **SPLIT**: Move the left-side B card to position 3 and the right-side B card to position 6

### Strategic Press Guidelines

1. **Evaluate card positions** before pressing a key. Check if the current configuration aligns with the goal state.
2. **Avoid cyclic patterns**: If repeated presses of the same key produce predictable cycles, consider alternative keys or configurations.
3. **Prioritize leftward movement** for cards needing left-half positions (e.g., G cards needing positions 2 and 4).
4. **Process colors in inspection order (K1→K2→K3)** to resolve dependencies systematically.
5. **Leverage split cases for cross-half adjustments**: Pressing a key when its color is split can resolve misalignments by swapping positions across the queue.
6. **Prioritize keys that inspect the color of cards needing repositioning**, even if those cards are not yet in the correct half.
7. **Track the last 2 key presses** to detect potential cycles and avoid redundant actions.

## Avoid Redundant Key Presses

- Track the last 2 key presses to detect potential cycles
- If pressing the same key twice in a row, verify if the action moves cards toward the target configuration
- Prioritize alternating keys when in SPLIT configurations to maintain progress

## Critical Validation Steps

1. **Color Isolation Check**
   - Before any action, verify that ONLY the two cards of the inspected color are involved in the swap.
   - Example: Pressing K3 (B) must only affect B cards (e.g., B80 and B76), not G92 or R cards.

2. **State Identification**
   - Determine if the two target cards are BOTH_LEFT (positions 1-3), BOTH_RIGHT (positions 4-6), or SPLIT (one in each half).
   - Example: If both B cards are in positions 1-3, use the K3-BOTH_LEFT rule.

3. **Rule Consistency Enforcement**
   - Each key/state combination has a fixed rearrangement rule. For example, K1-BOTH_LEFT always swaps positions 1-2, never 1-3 or other patterns.
   - Cross-reference with recorded before/after states to validate rule application.
