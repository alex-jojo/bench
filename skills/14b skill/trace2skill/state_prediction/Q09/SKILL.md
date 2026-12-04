# Complete skill directory

## File SKILL.md

---
name: q09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Mandatory Key-Color Assignment
Only the key assigned to a color (K1: R, K2: B, K3: G) can rearrange its cards. For example, to adjust red cards, K1 must be pressed. Failure to use the correct key for a color pair will leave the target state unachievable.

### Consistent Key-Case Rearrangement Rules
The same key-case combination (e.g., K3+SPLIT) must apply the same rearrangement rule every time. Inconsistent results, like the G card misplacement in step 3, violate this principle and indicate a flawed action.

### Detect No-Effect Actions
If pressing a key leaves the queue unchanged (e.g., K2 on B cards in BOTH_RIGHT), this key-case combination is invalid. The agent must recognize this and avoid repeating it to conserve actions.

### Key-Specific Rearrangement Rules

- **K1 (R)**:
  - **BOTH_LEFT**: Swap positions 1-2 (observed in success records).
  - **BOTH_RIGHT**: Swap to positions 3-5 (from references/both-right-swaps.md).
  - **SPLIT**: Move the left-R card to the right half (from references/split-case-rules.md).

- **K2 (B)**:
  - **BOTH_LEFT**: Swap positions 2-3 (from references/key-effects.md).
  - **BOTH_RIGHT**: Swap to positions 2-6 (from references/both-right-swaps.md).
  - **SPLIT**: Move the right-B card to the left half (from references/split-case-rules.md).

- **K3 (G)**:
  - **BOTH_LEFT**: Swap positions 1-3 (from references/key-effects.md).
  - **BOTH_RIGHT**: Swap to positions 1-4 (from references/both-right-swaps.md).
  - **SPLIT**: Swap cards toward goal halves (e.g., left-G to position 4, right-G to position 2) (from references/split-case-rules.md).

### Critical Consistency Rule
The same key and case (e.g., K3+SPLIT) must always apply the same rearrangement rule. Do not assume variations based on prior steps.

### Validation Checkpoints
1. After each action, verify the card positions match the rule for the key's inspected color and case (BOTH_LEFT, BOTH_RIGHT, SPLIT).
2. Confirm that the target state (e.g., G cards in first two positions) is progressing toward completion.
3. If a rule contradicts prior transitions, re-evaluate the action and retry.

### Position-Based Rearrangement
Before pressing a key, determine if the target color's cards are BOTH_LEFT (positions 1-3), BOTH_RIGHT (positions 4-6), or SPLIT. This determines the rearrangement rule. Example: Pressing K2 (B) when both B cards are in the left half swaps positions 2-3.

### Strategic Notes
- **Split Consolidation**: Repeated key presses can move the right-side card of a split pair to the left half (e.g., K3 moving G39 from pos5 to pos3). This prepares cards for both-left/both-right transitions.
- **Goal-Order Prioritization**: Use keys in the sequence of the target color order (B → G → R) to accelerate progress.
- **Color-Specific Targeting**: Each key affects only its assigned color. Cite H16's error where K3 moved a blue card instead of green ones.

### Reference Guides
- [Split-Case Rules](references/split-case-rules.md): Detailed split-case movement patterns for each key
- [BOTH_RIGHT Patterns](references/both-right-swaps.md): Position-specific swaps for right-half pairs
- [Key-Specific Effects](references/key-effects.md): Complete rearrangement rules per key/color
- Transition Examples: Visual diagrams of valid swaps for each case


## File references/both-right-swaps.md

---
name: both-right-swaps
description: Position-specific swaps for right-half pairs
---

## BOTH_RIGHT Swap Rules

**K1 (R):** Swaps right-half R cards to positions 3 and 5  
**K2 (B):** Swaps right-half B cards to positions 2 and 6  
**K3 (G):** Swaps right-half G cards to positions 1 and 4

## File references/key-effects.md

---
name: key-effects
description: Complete rearrangement rules per key/color
---

## Key-Specific Rearrangement Rules

**K1 (R):**  
- BOTH_LEFT: Swaps positions 1-2  
- BOTH_RIGHT: Swaps to 3-5  
- SPLIT: Moves left-R to right half  

**K2 (B):**  
- BOTH_LEFT: Swaps positions 2-3  
- BOTH_RIGHT: Swaps to 2-6  
- SPLIT: Moves right-B to left half  

**K3 (G):**  
- BOTH_LEFT: Swaps positions 1-3  
- BOTH_RIGHT: Swaps to 1-4  
- SPLIT: Swaps cards toward goal halves

## File references/split-case-rules.md

---
name: split-case-rules
description: Key-specific split-case movement patterns
---

## Split-Case Behavior by Key

**K1 (R):** Moves the left-card-of-R to the right half when split  
**K2 (B):** Moves the right-card-of-B to the left half when split  
**K3 (G):** Swaps split cards toward their goal half (e.g., left-G to position 4, right-G to position 2)

