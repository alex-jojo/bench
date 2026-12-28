---
name: state-prediction-q07-h04
description: |
  **Skill Output:**
---

**Skill Output:**  
The supported rules for key presses are:  
- **K1 (Blue):** When both cards are in **SPLIT** (one in each half), the **right Blue card moves one position to the left** (e.g., position 4 → 3, 6 → 5).  
- **K2 (Red):** When both cards are in **BOTH_RIGHT** (positions 4–6), the two Red cards are moved to **positions 3 and 5** (e.g., initial positions 4 and 6 → 3 and 5).  
- **K3 (Green):** When both cards are in **BOTH_LEFT** (positions 1–3), the two Green cards are **swapped** (e.g., positions 2 and 3 → 3 and 2).  

**Unresolved Cases:**  
- **K1 (Blue):** If both Blue cards are in **BOTH_LEFT** or **BOTH_RIGHT**, no evidence exists in the trajectory to determine the rule.  
- **K2 (Red):** If both Red cards are in **BOTH_LEFT**, no evidence exists.  
- **K3 (Green):** If both Green cards are in **BOTH_RIGHT**, no evidence exists.  

**Cited Trajectories:**  
- **H04** step 1: K2 (Red) in BOTH_RIGHT → Red cards move to positions 3 and 5.  
- **H04** step 2: K1 (Blue) in SPLIT → right Blue card moves from 4 → 3.  
- **H04** step 5: K1 (Blue) in SPLIT → right Blue card moves from 5 → 4.  
- **H04** step 7: K3 (Green) in BOTH_LEFT → Green cards swapped.  

**Observations:**  
- The terminal reward confirms the goal state was reached within the budget, validating the cumulative effect of the rules.  
- Failed episodes (not shown) may contain correct individual steps but are not analyzed here.

# Key Press State Prediction

## Purpose
Predict the outcome of key presses based on card positions and color rules.

## When to Use
- When analyzing key press sequences in a state-prediction task.
- When the key's color cards are in positions that require rearrangement (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- The current queue of six cards.
- The key being pressed (K1, K2, or K3).
- The color associated with the key (B, R, or G).
- The positions of the key's color cards in the queue.

## Workflow
[reuse skill: key-press-rearrangement | when: key pressed | provides: rearrangement of other color's cards]

## Verification
- Confirm that the other color's cards are rearranged according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The rearrangement must follow the specified rules for the key's color position.

## Output
The queue with the other color's cards rearranged based on the key's color position.
