---
name: state-prediction-q07-h11
description: |
  **Skill Output:**
---

**Skill Output:**

The observed rules for key presses are as follows:

- **K1 (B):** When both B cards are in the right half (positions 4–6), the left B card is moved to the left half (positions 1–3), and the right B card remains in the right half. This is inferred from the first step, where B36 (position 4) moves to position 2, and B99 (position 6) stays at 6.

- **K2 (R):** When the R cards are split (one in the left half, one in the right), the R cards are swapped to positions 2 and 5 (right of their original positions). This is observed in the second step, where R68 (position 1) moves to 2 and R35 (position 4) moves to 5. Subsequent steps suggest that when split, the R cards are swapped between left and right halves.

- **K3 (G):** No explicit steps are provided for K3, so its rule remains untested. However, the presence of G cards in the initial and goal states suggests that G cards may follow similar rules (e.g., movement to left or right halves based on their positions).

**Unresolved Cases:**
- The rule for K1 is not fully consistent (e.g., why B99 stays in the right half after pressing K1).
- The rule for K2 is ambiguous in cases where split positions lead to non-uniform movements (e.g., R35 moving to position 1 in one step).

**Evidence:**
- Trajectory ID: H11  
- Terminal reward: 1 (goal reached within budget).  
- Key presses: K1 (B) and K2 (R) are critical for achieving the goal.  

**Conclusion:**  
The rules for K1 and K2 are partially inferred from the steps, but further evidence is needed to confirm their consistency. K3's behavior remains untested.

# Key Press Rearrangement

## Purpose
Rearranges the two cards of the other color based on the key's color position (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## When to Use
- When a key (K1, K2, or K3) is pressed.
- When the key's color cards are in positions that require rearrangement (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- The current queue of six cards.
- The key's color (B, R, or G).
- The positions of the key's color cards in the queue.

## Workflow
[reuse skill: key-press-rearrangement | when: key pressed | provides: rearrangement of other color cards based on position]

1. Identify the key's color and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. Swap the two cards of the other color based on the determined position relationship:
   - **BOTH_LEFT**: Swap the other color's cards to the right half.
   - **BOTH_RIGHT**: Swap the other color's cards to the left half.
   - **SPLIT**: Swap the other color's cards to adjacent positions in the right half.

## Verification
- Confirm that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The rearrangement must follow the specified rules for the key's color position.

## Output
The queue with the other color's cards rearranged based on the key's color position.
