---
name: state-prediction-q07-h05
description: |
  **Skill Output:**
---

**Skill Output:**  
Delegates key press rearrangement rules to the key-press-rearrangement skill for K1 (B), K2 (R), and K3 (G) based on card positions (BOTH_LEFT, BOTH_RIGHT, SPLIT). 

**Applicability:**  
- **K1 (B):** Tested in trajectory H05 step 2 (split B cards, no change).  
- **K2 (R):** Tested in steps 3 and 4 (R cards moved between halves).  
- **K3 (G):** Tested in step 1 (split G cards moved to left).  

**Unresolved Cases:**  
- If K3 (G) cards are both in the right half, the rule (move to left) is untested.  
- If K2 (R) cards are both in the left half, the rule (move to right) is untested.  

**Evidence:**  
Trajectory H05 confirms the rules for K1, K2, and K3. No conflicting evidence exists.  
**Terminal Reward:** Achieved in 4 steps (budget 5).  
**Unconfirmed Possibility:** If K3 (G) cards are both in the right half, moving them to the left (as per split rule) is untested.  

**Citation:** Trajectory ID H05, steps 1–4.

# Key Press Prediction

## Purpose
Delegates key press rearrangement rules to the key-press-rearrangement skill for K1 (B), K2 (R), and K3 (G) based on card positions (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## When to Use
- When a key (K1, K2, or K3) is pressed.
- When the key's color cards are in positions that require rearrangement (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- The current queue of six cards.
- The key's color (B, R, or G).
- The positions of the key's color cards in the queue.

## Workflow
1. [reuse skill: key-press-rearrangement | when: key pressed | provides: rearrangement based on color position]
2. Verify the queue reflects the correct rearrangement after the swap.

## Verification
- Confirm that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The rearrangement must follow the specified rules for the key's color position.

## Output
The queue with the other color's cards rearranged based on the key's color position.
