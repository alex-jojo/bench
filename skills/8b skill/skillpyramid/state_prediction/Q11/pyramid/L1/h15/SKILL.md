---
name: state-prediction-q11-h15
description: |
  Rearrangement Rules for Key Presses with Color-Positional Swap
---

### Provisional Skill: Rearrangement Rules for Key Presses with Color-Positional Swap

**Purpose**  
Apply color-position-based card movements using the shared `color-position-swap` atomic skill to handle key presses for K1/R, K2/G, and K3/B.

**When to Use**  
- When the key's assigned color (K1: Red, K2: Green, K3: Blue) has two cards in the queue.  
- When the cards are in **BOTH_LEFT** (positions 1–3), **BOTH_RIGHT** (positions 4–6), or **SPLIT** (one in each half).  

**Inputs / Expected Context**  
- The queue of six distinct cards with IDs.  
- The color assigned to the key (K1/R, K2/G, K3/B).  
- The current positions of both cards of the assigned color.  

**Workflow**  
1. **Identify the key's color and position state**:  
   - Determine if the two cards of the assigned color are in **BOTH_LEFT**, **BOTH_RIGHT**, or **SPLIT** positions.  
2. **Invoke the shared atomic skill**:  
   ```text
   [reuse skill: color-position-swap | when: color and position state | provides: card movement]
   ```  
   - Pass the key's color (R, G, or B) and the detected position state (BOTH_LEFT, BOTH_RIGHT, SPLIT) to the `color-position-swap` skill.  
3. **Execute the movement**:  
   - The `color-position-swap` skill handles the rearrangement according to its defined rules for the color and state.  

**Verification**  
- Confirm the cards' positions in the queue after the operation.  
- Validate that the movement follows the `color-position-swap` skill's rules for the color and position state.  

**Constraints / Guardrails**  
- Applies only to the color assigned to the key (K1/R, K2/G, K3/B).  
- Assumes two distinct cards of the assigned color are present in the queue.  
- Does not handle overlapping moves or simultaneous key presses.  

**Output**  
- The queue with cards rearranged according to the `color-position-swap` skill's rules for the color and position state.
