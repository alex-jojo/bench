---
name: state-prediction-q07-h20
description: |
  **Skill Output:**
---

**Skill Output:**

The supported rules for key presses are as follows:  
- **K1 (Blue)**: When both Blue cards are in the same half (BOTH_LEFT or BOTH_RIGHT) or split (SPLIT), swap the two Blue cards with the two Green cards.  
- **K2 (Red)**: When both Red cards are in the same half (BOTH_LEFT or BOTH_RIGHT) or split (SPLIT), swap the two Red cards with the two Green cards.  
- **K3 (Green)**: When both Green cards are in the same half (BOTH_LEFT or BOTH_RIGHT) or split (SPLIT), swap the two Green cards with the two Red cards.  

**Applicability:**  
- **Trajectory H20** confirms these rules:  
  - **K3 (Green)**: Both Green cards in the right half (BOTH_RIGHT) → swapped with Red cards (steps 1 and 5).  
  - **K1 (Blue)**: Both Blue cards in the left half (BOTH_LEFT) → swapped with Green cards (step 2).  
  - **K2 (Red)**: Both Red cards in the right half (BOTH_RIGHT) → swapped with Green cards (step 4).  
  - **K3 (Green)**: Split Green cards → swapped with Red cards (step 3).  

**Unresolved Cases:**  
- The rule does not explicitly address scenarios where the other color's cards are not in the same positions as the key's cards, but the trajectories consistently show swaps between the two key colors regardless of their positions.  

**Citations:**  
- Trajectory H20 steps 1–5 demonstrate the consistent swapping of key-color pairs (Blue/Green, Red/Green, Green/Red) based on the position (BOTH_LEFT, BOTH_RIGHT, SPLIT).  

**Note:** The rules are derived from observed behavior in the provided trajectories and apply universally for the same key and case. No contradictions or alternative explanations are identified in the evidence.

# Key Press State Prediction

## Purpose
Predict the outcome of key presses based on color card positions and rearrangement rules.

## When to Use
- When analyzing key press effects in a queue with six cards.
- When the key's color cards are in positions that require rearrangement (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- The current queue of six cards.
- The key's color (B, R, or G).
- The positions of the key's color cards in the queue.

## Workflow
[reuse skill: key-press-rearrangement | when: key pressed | provides: color card rearrangement]
1. Identify the key's color and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. Trigger the rearrangement of the other color's cards via the key-press-rearrangement skill based on the determined position relationship.

## Verification
- Confirm that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The rearrangement must follow the specified rules for the key's color position.

## Output
The queue with the other color's cards rearranged based on the key's color position.
