---
name: state-prediction-q06-h01
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Key Press Behavior**  
When a key (K1, K2, or K3) is pressed, the two cards of the inspected color are swapped if they are in **split positions** (one in each half). If they are in the **same half**, they are **moved to the other half** (e.g., both in the first half → swapped to the second half, and vice versa).  

**Rules Supported by Trajectory H01:**  
1. **Split Case (SPLIT):**  
   - When both cards of the inspected color are in **split positions** (one in each half), they are **swapped**.  
   - Example: Step 1 (K2, B): B cards in positions 3 (first half) and 4 (second half) → swapped to positions 2 and 3.  

2. **Same Half Case (BOTH_LEFT/BOTH_RIGHT):**  
   - When both cards are in the **same half**, they are **moved to the other half** (e.g., both in the first half → moved to the second half, and vice versa).  
   - Example: Step 3 (K2, B): B cards in positions 2 and 3 (first half) → moved to positions 2 and 4 (second half).  

3. **Unchanged Queues:**  
   - Pressing a key may leave the queue unchanged if the color cards are already in the correct positions for the goal.  
   - Example: Step 2 (K1, G): G cards in positions 4 and 6 (second half) → no swap, but other cards are rearranged (e.g., R42 and B16 swapped).  

**Unverified Possibility:**  
- The rule for **same-half** cards (BOTH_LEFT/BOTH_RIGHT) may involve **rotating** the cards within the half instead of moving them to the other half. This is not confirmed by the trajectory.  

**Evidence Rules Out:**  
- The key press does **not** directly swap non-inspected cards (e.g., R42 and B16 in Step 2).  
- The goal is achieved in Step 4 via a **split swap** (G64 and G41), but this is not explicitly confirmed by the trajectory.  

**Residual Uncertainty:**  
- The exact mechanism for moving same-half cards (e.g., rotation vs. swapping) remains unclear.  
- The final step’s swap of B16 and G41 (Step 4) is not directly tied to the inspected color (G), suggesting alternative rules may apply.  

**Trajectory Cited:**  
- **H01**: Steps 1–4 demonstrate the split and same-half rules, with the final goal achieved via a split swap (K1, G).
