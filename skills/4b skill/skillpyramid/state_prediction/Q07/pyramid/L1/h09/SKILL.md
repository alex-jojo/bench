---
name: state-prediction-q07-h09
description: |
  **Skill Output:**
---

**Skill Output:**

The supported rules for key presses are as follows:

- **K1 (Blue):**  
  - **BOTH_RIGHT:** No change.  
  - **SPLIT:** Swap the two Blue cards (e.g., positions 3 and 5 → 4 and 6 in step 2).  
  - **BOTH_LEFT:** No evidence, but inferred as no change (e.g., step 4).

- **K2 (Red):**  
  - **SPLIT:** Swap the two Red cards (e.g., positions 1 and 4 → 2 and 5 in step 5).  
  - **BOTH_LEFT/BOTH_RIGHT:** Move both Red cards to the left half (e.g., positions 1 and 5 → 1 and 2 in step 3).  

- **K3 (Green):**  
  - **SPLIT:** No change (e.g., positions 2 and 4 remain unchanged in step 1).  
  - **BOTH_LEFT/BOTH_RIGHT:** Move both Green cards to the left half (e.g., positions 4 and 6 → 2 and 4 in step 2).  

**Unresolved Cases:**  
- **K2 (Red) in SPLIT:** In step 3, the action moved Red cards to the left half, but in step 5, swapping occurred. This inconsistency suggests the rule may depend on the specific positions or a hidden state condition not captured in the evidence.  
- **K3 (Green) in BOTH_RIGHT:** The rule to move cards to the left half is inferred but not explicitly confirmed in the evidence.  

**Key Observations:**  
- The terminal reward of 1 confirms the goal was reached via the sequence of steps.  
- The rule for **K1 (Blue)** in **SPLIT** consistently swaps cards, while **K2 (Red)** in **SPLIT** sometimes swaps, sometimes moves to the left half.  
- **K3 (Green)** in **SPLIT** has no effect, aligning with the first step.  

**Citations:**  
- Trajectory ID: H09, Steps 1, 2, 3, 5.  
- Terminal reward confirms the goal state was achieved.  

**Unconfirmed Possibility:**  
The rule for **K2 (Red)** in **SPLIT** may vary based on the specific positions of the cards, requiring further testing.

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
1. Identify the key's color and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. [reuse skill: key-press-rearrangement | when: key pressed and positions determined | provides: rearrangement of other color's cards]
   - The key-press-rearrangement skill handles the specific swapping logic based on the determined position.

## Verification
- Confirm that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The rearrangement must follow the specified rules for the key's color position.

## Output
The queue with the other color's cards rearranged based on the key's color position.
