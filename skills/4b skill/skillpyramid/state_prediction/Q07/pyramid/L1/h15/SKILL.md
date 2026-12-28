---
name: state-prediction-q07-h15
description: |
  **Skill Output:**
---

**Skill Output:**  
The rearrangement rules for keys K1, K2, and K3 are as follows:  
- **K1 (B):** When both B cards are in the left half (positions 1–3), the left B card is moved to the right half (positions 4–6), while the right B card remains in the left half.  
- **K2 (R):** When both R cards are in the left half, the left R card is moved to the right half. If both R cards are in the right half, no action is taken. If split, the cards are swapped.  
- **K3 (G):** When G cards are split (one in each half), they are swapped. If both are in the left half, they are moved to the right half.  

**Evidence:**  
- **K2 (R):** In trajectory H15, pressing K2 on initial queue (R cards in left half) moved the left R to the right half. Pressing K2 again on R cards in the right half had no effect.  
- **K1 (B):** In trajectory H15, pressing K1 on B cards in the left half (positions 1 and 3) moved the left B to the right half.  
- **K3 (G):** In trajectory H15, pressing K3 on split G cards (positions 2 and 4) swapped them, and pressing K3 on G cards in the left half moved them to the right half.  

**Unresolved Cases:**  
- The rule for K3 (G) when both cards are in the right half is not tested in the provided trajectories.  
- The rule for K2 (R) when both cards are in the right half (no action) is confirmed, but no evidence exists for other scenarios (e.g., when both cards are in the right half but not in the same positions).  

**Terminal Outcome:**  
The goal queue was achieved within the budget, confirming that the rules correctly rearrange cards to reach the target.

# Key Press Rearrangement (Reused)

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
1. Identify the key's color and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. [reuse skill: key-press-rearrangement | when: key color is [color] and position is [position] | provides: rearrange other color's cards]

## Verification
- Confirm that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The rearrangement must follow the specified rules for the key's color position.

## Output
The queue with the other color's cards rearranged based on the key's color position.
