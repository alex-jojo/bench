---
name: state-prediction-q09-h04
description: |
  Skill: Key Press Effects Based on Card Position and Color with Reuse
---

### Skill: Key Press Effects Based on Card Position and Color

#### Supported Rules:
1. **K2 (Blue)**:
   - **BOTH_LEFT** (cards in positions 1–3): Moves the **right card to the end of the queue**.  
     *Example*: In step 2, B90 (pos 1) and B42 (pos 2) → after pressing K2, B42 moves to position 6.
   - **SPLIT** (cards in positions 1 and 6): Moves the **left card to position 5**.  
     *Example*: In step 4, B90 (pos 1) and B42 (pos 6) → after pressing K2, B90 moves to position 5.
   - **BOTH_RIGHT** (cards in positions 4–6): No observable change.  
     *Example*: In step 5, B90 (pos 5) and B42 (pos 6) remain unchanged after pressing K2.

2. **K3 (Green)**:
   - **SPLIT** (cards in positions 3 and 6): Moves the **left card to position 5**.  
     *Example*: In step 1, G64 (pos 3) moves to position 5.
   - **BOTH_RIGHT** (cards in positions 4 and 5): Moves the **left card to position 2**.  
     *Example*: In step 3, G86 (pos 4) moves to position 2.
   - **BOTH_LEFT** (cards in positions 2 and 3): Moves the **left card to position 3** and the **right card to position 4**.  
     *Example*: In step 6, G64 (pos 2) moves to 3, G86 (pos 3) moves to 4.

#### Unresolved Cases:
- **K3 in BOTH_RIGHT (positions 4–6)**: The observed step (step 5) shows no change, but this could be due to the cards already being in a stable configuration or an untested rule (e.g., swapping or no action).
- **K2 in BOTH_RIGHT**: The lack of change in step 5 may indicate a rule that only applies when cards are not in their target positions, but this is untested.

#### Evidence-Ruled Out:
- **K2 in BOTH_LEFT**: The rule of moving the right card to the end is consistent across steps (step 2 and 4), so this is supported.
- **K3 in SPLIT**: The observed movement of the left card to position 5 is consistent, ruling out other rearrangement patterns.

#### Notes:
- The terminal reward (0) indicates the goal was not achieved within the budget, but the steps show partial progress (e.g., G cards near their goal positions in step 6).
- Alternative explanations for unobserved cases (e.g., K3 in BOTH_RIGHT) remain possible but are not confirmed by the trajectory.

[reuse skill: card-position-state-and-movement | when: determining position state and applying movement rules | provides: position-based rearrangement]
