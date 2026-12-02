---
name: state-prediction-q04-h19
description: |
  Provisional Skill for Instance Q04 with SPLIT Case Reuse
---

### Provisional Skill for Instance Q04

**Rules and Applicability:**

1. **K1 (Red):**
   - **BOTH_RIGHT:** If both red cards are in positions 4–6, pressing K1 moves the right red card to position 1.  
     *Example:* Trajectory H19, step 3: R58 (position 4) and R44 (position 6) → R44 moves to position 1.
   - **BOTH_LEFT:** If both red cards are in positions 1–3, pressing K1 has no effect.  
     *Example:* Trajectory H19, step 5: R44 (position 1) and R58 (position 2) → queue unchanged.
   - **SPLIT:** [reuse skill: split-case-right-to-left | when: SPLIT configuration for Red | provides: move right red card to left half]  
     *Example:* Trajectory H19, step 6: R44 (position 2) and R58 (position 4) → R58 moves to position 3.

2. **K2 (Green):**
   - **SPLIT:** [reuse skill: split-case-right-to-left | when: SPLIT configuration for Green | provides: move right green card to left half]  
     *Example:* Trajectory H19, step 2: G46 (position 2) and G29 (position 4) → G29 moves to position 3.
   - **BOTH_LEFT:** If both green cards are in positions 1–3, pressing K2 moves them to the right half.  
     *Example:* Trajectory H19, step 4: G46 (position 2) and G29 (position 3) → G46 moves to position 4.

3. **K3 (Blue):**
   - **SPLIT:** [reuse skill: split-case-right-to-left | when: SPLIT configuration for Blue | provides: move right blue card to left half]  
     *Example:* Trajectory H19, step 1: B88 (position 1) and B27 (position 4) → B27 moves to position 6.
   - **BOTH_RIGHT:** If both blue cards are in positions 4–6, pressing K3 moves the left blue card to the left half.  
     *Example:* Trajectory H19, step 6: B27 (position 4) and B88 (position 5) → B27 moves to position 3.

**Unresolved Cases:**
- **K2 (Green):** If both green cards are in the right half (positions 4–6), the effect is untested.
- **K3 (Blue):** If both blue cards are in the left half (positions 1–3), the effect is untested.
- **K1 (Red):** If both red cards are in a split configuration, the effect is untested.

**Evidence:**
- The terminal reward of 1 confirms the sequence of steps successfully achieved the goal, validating the rules applied in the trajectory.  
- Unchanged queues (e.g., step 5) demonstrate that pressing a key does not always alter the queue, even when applicable rules might suggest otherwise.  

This skill is provisional and applies only to the observed cases in the trajectory. Alternative explanations may exist for untested scenarios.
