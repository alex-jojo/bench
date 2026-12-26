---
name: state-prediction-q11-h14
description: |
  Skill: Color-Specific Rearrangement Rules Based on Positional Splitting
---

### Skill: Color-Specific Rearrangement Rules Based on Positional Splitting

#### Purpose  
Apply color-position swaps using the atomic `color-position-swap` skill to rearrange cards between halves based on color and position state.

#### When to Use  
- When the key's assigned color (K1: Red, K2: Green, K3: Blue) has two cards in the queue.  
- When the cards are in **BOTH_LEFT**, **BOTH_RIGHT**, or **SPLIT** states.  

#### Inputs / Expected Context  
- The queue of six distinct cards with IDs.  
- The color assigned to the key (K1/R, K2/G, K3/B).  
- The current positions of both cards of the assigned color.  

#### Workflow  
1. **BOTH_LEFT**: [reuse skill: color-position-swap | when: BOTH_LEFT | provides: move both cards to right half]  
2. **BOTH_RIGHT**: [reuse skill: color-position-swap | when: BOTH_RIGHT | provides: move both cards to left half]  
3. **SPLIT**: [reuse skill: color-position-swap | when: SPLIT | provides: swap left and right cards]  

#### Verification  
- Confirm the cards' positions in the queue after the operation.  
- Validate that the movement follows the specified rules for the color and state.  

#### Constraints / Guardrails  
- Applies only to the color assigned to the key (K1/R, K2/G, K3/B).  
- Assumes two distinct cards of the assigned color are present in the queue.  
- Does not handle overlapping moves or simultaneous key presses.  

#### Output  
- The queue with cards rearranged according to the specified rules for the color and position state.
