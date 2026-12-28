---
name: color-position-queue-rearrangement-abstract
description: |
  **Color-Position Queue Rearrangement through Key Presses**
---

# Color-Position Queue Rearrangement through Key Presses

## Purpose
A high-level framework for systematically applying color-based transformations to achieve target queue configurations via iterative key presses, leveraging positional states (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each color (G, R, B).

## When to Use
- When a key press (K1, K2, K3) is performed on a queue of six cards.
- When the color associated with the key has cards in specific positional states (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- When the goal is to reach a target queue configuration through iterative key presses.

## Inputs / Expected Context
- A queue of six distinct cards with two of each color (R, B, G).
- The color associated with the key press (G for K1, R for K2, B for K3).
- The current positional state of the color's cards in the queue (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- The target queue configuration to reach.

## Workflow
1. **Determine the color and key**: Identify the key (K1, K2, K3) and its associated color (G, R, B).
2. **Check the positional state**: Assess whether the color's cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT.
3. **Apply the rearrangement rule**: 
   - **BOTH_LEFT**: Move both cards to the left half (positions 1–3), swapping if needed.
   - **BOTH_RIGHT**: Move both cards to the right half (positions 4–6), swapping if needed.
   - **SPLIT**: Swap one card to the left half and one to the right half.
4. **Execute the action**: Rearrange the queue according to the rule, ensuring consistency for the same key and branch.
5. **Repeat**: Continue pressing keys until the target queue is reached or the budget is exhausted.

## Verification
- Confirm the queue matches the target configuration after a key press.
- Validate that the same key and branch use the same rearrangement rule each time.
- Ensure the goal state is achieved within the budget.

## Constraints / Guardrails
- The queue must contain exactly six distinct cards with two of each color.
- The same key and branch must use the same rearrangement rule across all instances.
- The goal state must be reachable through valid key presses within the budget.

## Output
A rearranged queue that matches the target configuration, achieved through a sequence of key presses based on color position states.
