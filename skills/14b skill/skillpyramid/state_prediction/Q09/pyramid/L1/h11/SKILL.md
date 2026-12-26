---
name: state-prediction-q09-h11
description: |
  Skill for Instance Q09
---

### Skill for Instance Q09

**Supported Rules:**

1. **K2 (Blue) - Split Case (one blue card in left 1-3, one in right 4-6):**  
   - Swap **positions 1 and 5**.  
   - *Evidence:* Trajectory H11, step 2: Blue cards were at positions 2 (left) and 5 (right). After pressing K2, the card at position 1 (G87) moved to 5, and the card at 5 (B21) moved to 1.

2. **K3 (Green) - Split Case (one green card in left 1-3, one in right 4-6):**  
   - [reuse skill: k3-green-split-rearrangement | when: K3 (Green) with split cards | provides: move left green to 4 and right green to 6]

3. **K2 (Blue) - Both Left Case (both blue cards in positions 1-3):**  
   - Move the **right blue card (position 2)** to position 6, and move the card at position 3 to position 2.  
   - *Evidence:* Trajectory H11, step 4: Blue cards were at positions 1 and 2 (both left). After pressing K2, the card at 2 (B70) moved to 6, and the card at 3 (R42) moved to 2.

**Unresolved Cases:**
- **K1 (Red) behavior** is not fully determined from the given trajectory. The observed steps for K1 (step 1) involve swapping the left red card (position 3) with position 4 and moving the card at position 4 (G87) to position 1, but this pattern is not repeated in other steps, leaving the rule ambiguous. Further data would be needed to confirm or refine this rule.

**Applicability:**
- The above rules apply when the inspection_colors map is {"K1": "R", "K2": "B", "K3": "G"} and the queue contains six distinct cards with each color appearing twice.  
- The rules are specific to the observed branch conditions (SPLIT, BOTH_LEFT, etc.) and should be applied accordingly.  

**Citations:**
- Trajectory H11, steps 2, 3, and 4.
