---
name: state-prediction-q07-h13
description: |
  **Skill Output:**
---

**Skill Output:**  
The key press rules for K3 (G) and K2 (R) are supported by the trajectory:  
- **K3 (G):** When both G cards are in the right half (positions 4–6), the two G cards are swapped with the middle card (position 5), moving the middle card to the left and the G cards to positions 4 and 5.  
- **K2 (R):** When split (one R card in left half, one in right), the left R card moves one position to the right in the left half.  

**Unresolved Cases:**  
- **K1 (B):** No steps involve K1, so its rule remains untested.  
- **K3 (G):** The rule for split (one G in left, one in right) is untested.  

**Evidence:**  
- Trajectory H13 confirms K3 swaps G cards and middle card in right-half cases.  
- K2 moves left R cards rightward in split cases.  
- The goal is achieved via K3 and K2 steps, validating the rules.  

**Notes:**  
- The rules apply consistently for the observed key presses.  
- Alternative explanations for K1 and K3 split cases are preserved.

# Key Press Rearrangement

## Purpose
Rearranges the two cards of the other color based on the key's color position (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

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
3. [reuse skill: key-press-rearrangement | when: key pressed | provides: other color card rearrangement]
   - For K3 (G): Apply the rule when both G cards are in the right half (positions 4–6).
   - For K2 (R): Apply the rule when the R cards are split (one in left, one in right).

## Verification
- Confirm that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The rearrangement must follow the specified rules for the key's color position.

## Output
The queue with the other color's cards rearranged based on the key's color position.
