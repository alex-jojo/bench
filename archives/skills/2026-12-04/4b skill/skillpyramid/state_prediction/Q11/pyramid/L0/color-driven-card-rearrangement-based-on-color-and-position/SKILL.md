---
name: color-driven-card-rearrangement-based-on-color-and-position
description: |
  A canonical skill for rearranging card queues based on color-assigned keys and positional analysis, merging identical workflows from source skills.
---

# Color-Driven Card Rearrangement Based on Color and Position

## Purpose  
To manipulate the queue of six cards by pressing keys (K1: R, K2: G, K3: B) based on the positions of the two cards of the assigned color, aiming to reach a target state within a budget.

## When to Use  
- When the goal requires rearranging cards of specific colors (R, G, B) based on their positions in the queue.  
- When the queue contains six distinct cards, and the task involves moving cards between halves (left: 1–3, right: 4–6) or swapping split cards.

## Inputs / Expected Context  
- A queue of six distinct cards.  
- A target state (e.g., specific card positions).  
- A budget of actions (presses).  
- The color-assigned keys (K1: R, K2: G, K3: B).

## Workflow  
1. **Identify the color key** (K1, K2, or K3) and its associated color (R, G, B).  
2. **Check the positions of the two cards of the color**:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in each half.  
3. **Apply the color-specific rule**:  
   - **BOTH_LEFT / BOTH_RIGHT**: Move the cards to the opposite half (e.g., swap to the other half).  
   - **SPLIT**: Rearrange the cards so one is in each half (e.g., swap positions).  
4. **Repeat until the target state is achieved or the budget is exhausted.**

## Verification  
- Confirm the queue matches the target state.  
- Ensure the number of actions does not exceed the budget.

## Constraints / Guardrails  
- The same key and case (e.g., K2, G) use consistent rearrangement rules.  
- Pressing a key that leaves the queue unchanged still costs one action.  
- Edge cases (e.g., untested split rules) may require further refinement.

## Output  
A rearranged queue that achieves the target state within the budget, or a state where the goal is unattainable due to constraints.
