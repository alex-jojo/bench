---
name: state-prediction-q09-h08
description: |
  Skill: Rearrangement Rules for Keys Based on Color Positioning with Shared Logic
---

### Skill: Rearrangement Rules for Keys Based on Color Positioning

**Supported Rules:**

1. **Key K2 (Blue):**
   - **BOTH_LEFT**: Move the **right** blue card to the right half (positions 4–6), keeping the left blue card in place.  
     *Example:* Initial blue cards at positions 1 and 2 → After pressing K2, blue cards at 1 and 6.  
   - **SPLIT**: Move the **left** blue card to the right half.  
     *Example:* Blue cards at 1 and 6 → After pressing K2, blue cards at 5 and 6.  
   - **BOTH_RIGHT**: No change.  
     *Example:* Blue cards at 5 and 6 → Pressing K2 leaves them unchanged.  

2. **Key K3 (Green):**
   - **BOTH_LEFT**: No change.  
     *Example:* Green cards at 2 and 3 → Pressing K3 leaves them unchanged.  
   - **SPLIT**: Move the **left** green card to the right half.  
     *Example:* Green cards at 2 and 6 → Pressing K3 would move the left green to the right.  
   - **BOTH_RIGHT**: Move the **right** green card to the left half.  
     *Example:* Green cards at 4 and 6 → Pressing K3 would move the right green to the left.  

3. **Key K1 (Red):**
   - **BOTH_RIGHT**: Move the **right** red card to the left half, shifting the left red card leftward.  
     *Example:* Red cards at 4 and 5 → After pressing K1, red cards at 3 and 4, with the first card (non-red) moved to the end.  
   - **SPLIT**: Move the **right** red card to the left half.  
     *Example:* Red cards at 3 and 4 → After pressing K1, red cards at 1 and 3.  
   - **BOTH_LEFT**: Move the **right** red card to the right half.  
     *Example:* Red cards at 1 and 3 → After pressing K1, red cards at 1 and 6.  

**Unresolved Cases:**  
- **K3 (Green)**: No explicit examples of **BOTH_RIGHT** or **SPLIT** scenarios in the trajectory. Rules for these cases are inferred but not directly validated.  
- **K1 (Red)**: The **BOTH_LEFT** case requires further observation to confirm the exact rearrangement pattern.  

**Evidence from Trajectory H08:**  
- K2's behavior aligns with moving blue cards to the right half when both are in the left or split.  
- K3's inaction when both green cards are in the left confirms the **BOTH_LEFT** rule.  
- K1's movement of red cards from the right to the left half supports the **BOTH_RIGHT** and **SPLIT** rules.  

**Notes:**  
- The rules are derived from the observed transitions in the trajectory.  
- Untested scenarios (e.g., K3's **BOTH_RIGHT**) may require additional data for validation.  
- The terminal reward (reward: 1) confirms the goal was achieved, validating the cumulative effect of the rules.

[reuse skill: position-based-rearrangement | when: identifying position cases | provides: general position-based movement framework]
