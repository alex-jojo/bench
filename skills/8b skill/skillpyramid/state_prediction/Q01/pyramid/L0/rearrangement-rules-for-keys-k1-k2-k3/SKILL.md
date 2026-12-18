---
name: rearrangement-rules-for-keys-k1-k2-k3
description: |
  Unified rearrangement rules for keys K1 (Red), K2 (Blue), and K3 (Green) based on color and position, combining consistent patterns from multiple trajectories.
---

# Rearrangement Rules for Keys K1, K2, and K3

## Purpose
Define standardized actions for keys K1 (Red), K2 (Blue), and K3 (Green) based on the relative positions of their cards (BOTH_LEFT, BOTH_RIGHT, SPLIT), consolidating observed patterns from multiple trajectories.

## When to Use
- When applying key presses to rearrange the queue based on color and position.
- For both tested and untested cases, following the documented rules.

## Inputs / Expected Context
- A queue of six distinct cards with IDs and colors.
- The inspected color for the current key (R, B, or G).
- The positions of the two cards of the inspected color.

## Workflow
1. **Identify the case** (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on the positions of the two cards of the inspected color.
2. **Apply the rule** for the key and case:
   - **K1 (Red):**
     - **BOTH_LEFT**: Swap the two R cards.
     - **BOTH_RIGHT**: Move the leftmost R card to the end.
     - **SPLIT**: Move the rightmost R card to the front.
   - **K2 (Blue):**
     - **BOTH_LEFT**: Move the rightmost B card to the end.
     - **BOTH_RIGHT**: Move the leftmost B card to the front.
     - **SPLIT**: Swap the two B cards.
   - **K3 (Green):**
     - **BOTH_LEFT**: Move the leftmost G card to the end.
     - **BOTH_RIGHT**: Swap the two G cards.
     - **SPLIT**: Move the rightmost G card to the end.
3. **Execute the action** (swap or move) on the queue.
4. **Record the result** and proceed to the next step.

## Verification
- Confirm the queue changes match the expected action (swap or move) for the key and case.
- Validate against known examples from trajectories (e.g., H01, H02, H06, H12, H15).

## Constraints / Guardrails
- Rules apply only to the cases explicitly tested in the trajectories.
- Unresolved cases (e.g., K1 in BOTH_RIGHT, K2 in BOTH_LEFT) are not covered by this skill and may require further testing.
- Actions are applied to the entire queue, not individual cards.

## Output
- A modified queue reflecting the rearrangement based on the key and case.
- A record of the action taken (swap or move) for audit or debugging.
