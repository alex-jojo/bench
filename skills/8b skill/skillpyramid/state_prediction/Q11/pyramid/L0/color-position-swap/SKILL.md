---
name: color-position-swap
description: |
  Atomic skill for moving cards between halves based on color and position state
---

### Skill: Color-Positional Swap

**Purpose**  
Move cards between left and right halves based on their color and current position state (BOTH_LEFT, BOTH_RIGHT, SPLIT).

**When to Use**  
- When the key's assigned color (K1: Red, K2: Green, K3: Blue) has two cards in the queue.  
- When the cards are in **BOTH_LEFT** (positions 1–3), **BOTH_RIGHT** (positions 4–6), or **SPLIT** (one in each half).  

**Inputs / Expected Context**  
- The queue of six distinct cards with IDs.  
- The color assigned to the key (K1/R, K2/G, K3/B).  
- The current positions of both cards of the assigned color.  

**Workflow**  
1. **BOTH_LEFT**: Move both cards to the right half (positions 4–6), maintaining their original order.  
2. **BOTH_RIGHT**: Move both cards to the left half (positions 1–3), maintaining their original order.  
3. **SPLIT**: Move the right-half card to the left half (position immediately before the left card's original position), leaving the left card in place.  
[reuse skill: color-position-swap | when: color-position-swap is required | provides: card rearrangement logic]

**Verification**  
- Confirm the cards' positions in the queue after the operation.  
- Validate that the movement follows the specified rules for the color and state.  

**Constraints / Guardrails**  
- Applies only to the color assigned to the key (K1/R, K2/G, K3/B).  
- Assumes two distinct cards of the assigned color are present in the queue.  
- Does not handle overlapping moves or simultaneous key presses.  

**Output**  
- The queue with cards rearranged according to the specified rules for the color and position state.
