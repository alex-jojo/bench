---
name: key-color-rearrangement-rules
description: |
  A canonical skill defining how key presses (K1: Red, K2: Blue, K3: Green) rearrange the queue based on the inspected color and the positions of the two cards of that color.
---

# Key-Color Rearrangement Rules

## Purpose
Define consistent rules for key presses based on the inspected color and the positions of the two cards of that color, ensuring predictable and reusable behavior across trajectories.

## When to Use
- When a key (K1, K2, or K3) is pressed, determine the branch (BOTH_LEFT, BOTH_RIGHT, or SPLIT) based on the positions of the two cards of the inspected color.
- Apply the corresponding action (swap or move) as per the rules for the key and branch.

## Inputs / Expected Context
- A queue of six distinct cards with two cards of each color (R, B, G).
- The inspected color for the current key press (K1: R, K2: B, K3: G).
- The positions of the two cards of the inspected color in the queue.

## Workflow
1. **Determine the branch** for the inspected color:
   - **BOTH_LEFT**: Both cards are in positions 1–3.
   - **BOTH_RIGHT**: Both cards are in positions 4–6.
   - **SPLIT**: One card is in each half (positions 1–3 and 4–6).

2. **Apply the action based on the key and branch**:
   - **K1 (Red)**:
     - **BOTH_LEFT / BOTH_RIGHT**: Swap the two red cards.
     - **SPLIT**: Move the right red card to the front.
   - **K2 (Blue)**:
     - **BOTH_LEFT / BOTH_RIGHT**: Swap the two blue cards.
     - **SPLIT**: Swap the two blue cards.
   - **K3 (Green)**:
     - **BOTH_LEFT / BOTH_RIGHT**: Swap the two green cards.
     - **SPLIT**: Move the right green card to the end.

3. **Execute the action** (swap or move) as specified, updating the queue accordingly.

## Verification
- Confirm that the action (swap or move) aligns with the inspected color and branch.
- Validate that the queue reflects the expected rearrangement after the key press.
- Ensure that the same key and branch consistently apply the same rule across all trajectories.

## Constraints / Guardrails
- The same key and branch always use the same rule (swap or move) as defined in this skill.
- Actions that leave the queue unchanged still count as one action.
- The rules apply to all valid configurations of the queue, including edge cases where cards are adjacent or in specific positions.

## Output
A modified queue reflecting the result of the key press action, with the two cards of the inspected color rearranged according to the defined rules.
