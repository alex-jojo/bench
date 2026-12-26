# Complete skill directory

## File SKILL.md

---
name: q02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

When executing an action:
1. Identify the inspected color via the key's inspection_colors mapping (K1=B, K2=G, K3=R)
2. Locate both cards of that color in the queue
3. Apply swaps ONLY between those two cards based on their positions:
   - BOTH_LEFT: swap positions 1-3 (specifically the two cards in this range)
   - BOTH_RIGHT: swap positions 4-6 (specifically the two cards in this range)
   - SPLIT: swap one card from positions 1-3 with one card from positions 4-6
4. The same key/case combination must use the exact same rearrangement rule each time (e.g., K1+BOTH_LEFT always swaps the same position pair)

### Key-Specific Color Focus
Actions must exclusively affect the color assigned to the pressed key. For example, pressing K1 (B) only involves blue cards, K2 (G) only involves green cards, and K3 (R) only involves red cards. Any move involving other colors is invalid.

### Case-Dependent Rearrangement Consistency
The same key-case combination (e.g., K1 + SPLIT) must produce identical rearrangements across all states. For example, K1's SPLIT case always swaps the two blue cards between halves, while K2's BOTH_LEFT case always swaps the two green cards within the left half.

### Half-Boundary Preservation
BOTH_LEFT and BOTH_RIGHT cases must keep the inspected color's cards strictly within their respective halves. For example, K3's BOTH_RIGHT case must only rearrange red cards within positions 4-6, never moving them to positions 1-3.

### Case-Specific Handling
- **BOTH_LEFT**: Both cards are in positions 1-3. Apply a rule that swaps their positions within the left half (e.g., positions 1↔3).
- **BOTH_RIGHT**: Both cards are in positions 4-6. Apply a rule that swaps their positions within the right half (e.g., positions 4↔6).
- **SPLIT**: Cards are in different halves. Apply a rule that moves the left-card to the end of the right half (e.g., position 3→6) and the right-card to the start of the left half (e.g., position 5→1).

### Key-Specific Rearrangement Rules
Apply these precise rules based on key/color and card distribution, verified by failure memories:

**K1 (Blue)**
- **BOTH_LEFT**: Swap the first B in the left half (positions 1-3) with the first non-B in the left half (observed in H13).
- **BOTH_RIGHT**: Swap the first B in the right half (positions 4-6) with the first non-B in the left half (H13).
- **SPLIT**: Move the rightmost B to position 3 (H14), and swap left B with position 4 (H14).

**K2 (Green)**
- **BOTH_LEFT**: Swap the first G in the left half with the first non-G in the left half (H13).
- **BOTH_RIGHT**: Move the first G to position 1 while leaving the second G unchanged (H14).
- **SPLIT**: Swap left G with position 4 and right G with position 3 (H14).

**K3 (Red)**
- **BOTH_LEFT**: Rotate positions within the left half (e.g., 1→3, 2→1, 3→2) (H13).
- **BOTH_RIGHT**: Swap the first R in the right half with the first non-R in the left half (H13).
- **SPLIT**: Move the right-side R to position 1 and shift the left-side R to position 2 (H14).

Before applying any key action, verify the inspected color's card positions match the documented rules. Cross-half swaps must follow the specific position mappings outlined above.

### Practical Execution Strategies
- **Prioritize Left-Half Grouping**: When possible, group pairs in the left half (positions 1-3) first to simplify subsequent swaps.
- **Iterative Split-Swap Sequence**: Use split actions first to reposition cards, then apply grouped actions to finalize placements.
- **Avoid Redundant Actions**: If target cards are already in their goal positions, skip pressing the key to conserve budget.
- **Verify Goal State**: After every action, compare the current queue to the target state. If matched, terminate with reward 1.

### Reference for Detailed Examples
See [references/transition-rules.md](references/transition-rules.md) for annotated examples of key-case transitions and their corresponding rules.


## File references/transition-rules.md

---
name: transition-rules-examples
description: Annotated examples of key-case transitions and their rules
---

## Transition Rule Examples

### K2 (G) - SPLIT Case
**Before**: G65 (pos3), G44 (pos5)  
**After**: G44 (pos3), G65 (pos6)  
**Rule**: Swap left-half card (pos3) with right-half card (pos5), then move the original left card to the end of the right half (pos6).

### K1 (B) - SPLIT Case
**Before**: B58 (pos2), B60 (pos4)  
**After**: B60 (pos2), B58 (pos1)  
**Rule**: Move the right-half card (pos4) to the start of the left half (pos1), and the left-half card (pos2) to the end of the right half (pos4).

### K1 (B) - BOTH_LEFT Case
**Before**: B58 (pos1), B60 (pos3)  
**After**: B60 (pos1), B58 (pos3)  
**Rule**: Swap the two cards within the left half (positions 1↔3).

