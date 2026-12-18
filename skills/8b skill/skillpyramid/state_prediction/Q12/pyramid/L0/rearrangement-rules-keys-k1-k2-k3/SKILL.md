---
name: rearrangement-rules-keys-k1-k2-k3
description: |
  Unified rearrangement rules for keys K1 (Blue), K2 (Green), and K3 (Red) based on color position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT)
---

# Rearrangement Rules for Keys K1, K2, K3

## Purpose
Define consistent rearrangement rules for keys K1 (Blue), K2 (Green), and K3 (Red) based on the positions of their associated color cards (BOTH_LEFT, BOTH_RIGHT, SPLIT). These rules are derived from observed patterns across multiple trajectories.

## When to Use
- When pressing a key, determine the color position case (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the assigned color.
- Apply the corresponding rule to rearrange the queue.

## Inputs / Expected Context
- Inspection_colors: {"K1": "B", "K2": "G", "K3": "R"}
- Queue of six distinct cards (positions 1–6), with each color appearing exactly twice.

## Workflow
1. **Identify Case**: Determine if the color cards are in BOTH_LEFT (positions 1–3), BOTH_RIGHT (positions 4–6), or SPLIT (one in each half).
2. **Apply Rule**:
   - **K1 (Blue)**:
     - **BOTH_LEFT**: Swap the two blue cards with the next card in the queue (position 4). Example: B at positions 1 and 3 → swap with positions 2 and 4.
     - **BOTH_RIGHT**: No change.
     - **SPLIT**: Move the left blue card to position 3. Example: B at positions 1 and 4 → move left B to position 3.
   - **K2 (Green)**:
     - **BOTH_LEFT**: Move the left green card to the end (position 6). Example: G at positions 1 and 2 → move left G to position 6.
     - **BOTH_RIGHT**: No change.
     - **SPLIT**: Move the right green card to position 3. Example: G at positions 2 and 6 → move right G to position 3.
   - **K3 (Red)**:
     - **BOTH_LEFT**: Swap the two red cards. Example: R at positions 1 and 2 → swap to positions 2 and 1.
     - **BOTH_RIGHT**: Move the right red card to position 1. Example: R at positions 5 and 6 → move right R to position 1.
     - **SPLIT**: Move the right red card to position 4. Example: R at positions 2 and 5 → move right R to position 4.

## Verification
- Confirm the queue state after applying the rule matches the expected transformation.
- Ensure the same key and case always apply the same rule across trajectories.

## Constraints / Guardrails
- Rules apply only to the specified color and position cases.
- Unresolved cases (e.g., K1 BOTH_RIGHT, K2 BOTH_LEFT) are not covered in this skill.
- Actions that leave the queue unchanged still cost one action.

## Output
- Modified queue state based on the applied rearrangement rule.
