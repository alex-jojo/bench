---
name: state-prediction-q10-h09
description: |
  Skill for Q10 instance using position-based card rearrangement via shared atomic operations
---

### Provisional Skill for Instance Q10

**Supported Rules:**
1. **K2 (Blue) - BOTH_RIGHT Case:**  
   [reuse skill: position-based-card-rearrangement | when: K2 pressed with BOTH_RIGHT | provides: leftmost blue card to position 1]  
   *Evidence:* Trajectory H09, Step 1: Blue cards `B6` (pos 4) and `B42` (pos 5) → after pressing K2, `B6` moves to position 1, `B42` stays at pos 5.

2. **K3 (Red) - SPLIT Case:**  
   [reuse skill: position-based-card-rearrangement | when: K3 pressed with SPLIT | provides: rightmost red card to position 2, leftmost to position 4]  
   *Evidence:* Trajectory H09, Step 2: Red cards `R81` (pos 3) and `R3` (pos 6) → after pressing K3, `R3` moves to pos 2, `R81` moves to pos 4.

**Applicability:**  
These rules apply to the recorded conditions in Trajectory H09. Other instances may require adjustments or additional rules.  

**Caveats:**  
- The observed rules are derived from a single trajectory and may not generalize to all scenarios.  
- Untested cases (e.g., K2 on BOTH_LEFT) are now handled by the shared atomic skill's general logic.  

**Example:**  
To achieve the goal state in H09, the sequence **K2 → K3 → K2 → K3** was used, leveraging the shared atomic skill's rules for both K2 and K3.
