---
name: state-prediction-q11-h06
description: |
  Delegate card rearrangement to the reusable `color-position-swap` skill based on key color and position state
---

### Skill: Rearrangement Rules for Key Presses Based on Color Positioning

**Purpose**  
Delegate card rearrangement to the reusable `color-position-swap` skill based on key color and position state.  

**When to Use**  
- When the key's assigned color (K1/R, K2/G, K3/B) has two cards in the queue.  
- When the cards are in **BOTH_LEFT**, **BOTH_RIGHT**, or **SPLIT** states.  

**Inputs / Expected Context**  
- The queue of six distinct cards with IDs.  
- The color assigned to the key (K1/R, K2/G, K3/B).  
- The current positions of both cards of the assigned color.  

**Workflow**  
1. Identify the key's assigned color (K1/R, K2/G, K3/B).  
2. Determine the position state (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the color's cards.  
3. [reuse skill: color-position-swap | when: determined color and state | provides: rearrange cards]  

**Verification**  
- Confirm the cards' positions in the queue after the operation.  
- Validate that the movement follows the specified rules for the color and state.  

**Constraints / Guardrails**  
- Applies only to the color assigned to the key (K1/R, K2/G, K3/B).  
- Assumes two distinct cards of the assigned color are present in the queue.  
- Does not handle overlapping moves or simultaneous key presses.  

**Output**  
- The queue with cards rearranged according to the specified rules for the color and position state.
