---
name: state-prediction-q11-h02
description: |
  Skill for applying color-position swaps with specific key-color mappings
---

### Skill: State Prediction Q11 H02

**Purpose**  
Apply color-position swaps using predefined key-color mappings (K1/R, K2/G, K3/B) to rearrange card positions based on their state (BOTH_LEFT, BOTH_RIGHT, SPLIT).

**When to Use**  
- When executing actions for the specific key-color pairs: K1 (Red), K2 (Green), K3 (Blue).  
- When the cards of the assigned color are in positions that qualify as BOTH_LEFT, BOTH_RIGHT, or SPLIT.

**Inputs / Expected Context**  
- The queue of six distinct cards with IDs.  
- The key pressed (K1, K2, or K3) and its associated color (R, G, B).  
- The current positions of both cards of the assigned color.  

**Workflow**  
1. **Identify Key-Color Mapping**:  
   - K1 → Red (R), K2 → Green (G), K3 → Blue (B).  
2. **Determine Card State**:  
   - Check if the two cards of the assigned color are in **BOTH_LEFT** (positions 1–3), **BOTH_RIGHT** (positions 4–6), or **SPLIT** (one in each half).  
3. **Invoke Color-Positional Swap**:  
   ```text
   [reuse skill: color-position-swap | when: {color} state {state} | provides: card repositioning]
   ```  
   - For **K1/R**: Use the atomic skill with color `R` and the detected state.  
   - For **K2/G**: Use the atomic skill with color `G` and the detected state.  
   - For **K3/B**: Use the atomic skill with color `B` and the detected state.  

**Verification**  
- Confirm the cards' positions in the queue after the operation.  
- Validate that the movement follows the atomic skill's rules for the color and state.  

**Constraints / Guardrails**  
- Applies only to the key-color pairs defined in this skill (K1/R, K2/G, K3/B).  
- Assumes two distinct cards of the assigned color are present in the queue.  
- Does not handle overlapping moves or simultaneous key presses.  

**Output**  
- The queue with cards rearranged according to the atomic skill's rules for the specified color and position state.
