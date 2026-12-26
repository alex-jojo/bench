# Complete skill directory

## File SKILL.md

---
name: q10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

Before applying an action:
1. Identify both cards of the inspected color using inspection_colors
2. Determine their positions (1-3, 4-6, or split)
3. Apply the corresponding rule:
   - BOTH_LEFT: Swap/reorder cards in positions 1-3 of the target color
   - BOTH_RIGHT: Swap/reorder cards in positions 4-6 of the target color
   - SPLIT: Perform distinct action on both halves (left and right) containing target color cards
4. Verify the action only affects the identified positions and cards

### Key-Specific Rearrangement Rules

- **K1 (G)**:
  - **BOTH_LEFT**: Swap positions within left half (1-3), do not cross into right half
  - **BOTH_RIGHT**: Swap positions within right half (4-6)
  - **SPLIT**: Swap across the queue (position 1↔6, 2↔5, 3↔4)

- **K2 (B)**:
  - **BOTH_LEFT**: Swap positions within left half (1-3)
  - **BOTH_RIGHT**: Swap positions within right half (4-6)
  - **SPLIT**: Swap across the queue (position 1↔6, 2↔5, 3↔4)

- **K3 (R)**:
  - **BOTH_LEFT**: Swap positions within left half (1-3)
  - **BOTH_RIGHT**: Swap positions within right half (4-6)
  - **SPLIT**: Swap across the queue (position 1↔6, 2↔5, 3↔4)

See [references/transition-rules.md](references/transition-rules.md) for detailed examples of these rules in action.

### Critical Execution Requirements

1. **Re-evaluate positions after every press** - The card configuration changes with each action, so consecutive presses require full re-analysis of card positions
2. **Maintain original order within halves** - When moving cards between halves, preserve their original sequence relative to their starting half
3. **Never cross half boundaries** - Cards in left half (1-3) must stay in left half for BOTH_LEFT cases, and similarly for right half

### Stability Priority
Once the goal card reaches position 1, subsequent actions must avoid displacing it until the target state is fully achieved.

### Observed Transition Patterns

- **Reverse Same-Half**: When both inspected color cards are in the same half (left or right), pressing their key reverses that half's order. Example: [B88, G70, G51] → [G70, G51, B88].

- **Consolidate Split Pairs**: When inspected color cards are split across halves, pressing their key moves both to the same half (typically the right half). Example: K3 (R) moved R39 to front and R18 to position 3.

- **Finalize Target Alignment**: When inspected color cards are already in their target half, pressing their key completes the goal state without further rearrangement.

### Case-Specific Rules

- **Split Case (SPLIT)**: Pressing the key swaps the positions of the two target cards across the queue. Example: K2 (B) with cards at positions 2 and 5 → positions 5 and 2.

- **BOTH_RIGHT Case**: Pressing the key swaps the two target cards within the right half. Example: K1 (G) with cards at 4 and 5 → 5 and 4.

- **Iterative Key Use**: Repeated key presses gradually position cards toward goals. Example: Two K2 presses moved blue cards from 6 → 5 → 4.

### Prioritization Strategy
Prioritize keys that align with the goal's color sequence (K1: G, K2: B, K3: R) to resolve one color at a time.

### Critical Execution Workflow
1. **Pre-press validation**: Explicitly verify target color card positions to determine case (BOTH_LEFT, BOTH_RIGHT, SPLIT)
2. **Rule application**: Apply exact key-case rearrangement rule
3. **State reevaluation**: After each action, reassess queue configuration before next action
4. **Position tracking**: Maintain mental map of card locations across steps to ensure consistency

See [Detailed Transition Rules](references/transition-rules.md) for examples and evidence.


## File references/transition-rules.md

---
name: transition-rules-examples
description: Detailed examples of key-specific rearrangement rules
---

## Transition Rule Examples

### K2 (Blue) - BOTH_LEFT Case
**Before**: [R44, B66, B76, R89, G44, G30]  
**Action**: Press K2  
**After**: [R44, B76, B66, R89, G44, G30]  
*Explanation: Blue cards at positions 2 and 3 are swapped internally.*

### K1 (Green) - SPLIT Case
**Before**: [G44, B66, R44, R89, B76, G30]  
**Action**: Press K1  
**After**: [G30, B66, R44, R89, B76, G44]  
*Explanation: Green cards at positions 1 and 6 are swapped across the queue.*

### K3 (Red) - SPLIT Case
**Before**: [G44, B66, R44, R89, B76, G30]  
**Action**: Press K3  
**After**: [G44, B66, R89, R44, B76, G30]  
*Explanation: Red cards at positions 3 and 4 are swapped across the queue.

### Reverse Same-Half Example
**Before**: [B88, G70, G51] 
**Action**: Press K2 (B) 
**After**: [G70, G51, B88] 
*Explanation: Both B cards in the left half are reversed.*

