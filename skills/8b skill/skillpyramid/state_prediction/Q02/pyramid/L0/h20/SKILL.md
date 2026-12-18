---
name: state-prediction-q02-h20
description: |
  Skill: Rearrangement Rules for Keys Based on Card Positions
---

### Skill: Rearrangement Rules for Keys Based on Card Positions

**Rules for Each Key:**

- **K1 (Blue):**
  - **BOTH_LEFT:** No change. (Observed in step 5: B cards at positions 1 and 3 remained unchanged.)
  - **BOTH_RIGHT:** Move both cards to positions 3 and 4. (Observed in steps 2 and 3: B cards at positions 5/6 moved to 4/5, and 4/5 moved to 3/4.)
  - **SPLIT:** Move the right B card to the left. (Observed in step 6: B cards at positions 1 and 3 remained unchanged; no explicit split case in this trajectory.)

- **K2 (Green):**
  - **BOTH_LEFT:** Move both cards to positions 1 and 2. (Observed in step 1: G cards at 1/3 moved to 1/2.)
  - **BOTH_RIGHT:** Move the first G card to position 1 and the second to position 5. (Observed in step 6: G cards at 4/5 moved to 1/5.)
  - **SPLIT:** No change. (Observed in step 7: G cards at 1/5 remained unchanged.)

- **K3 (Red):**
  - **BOTH_LEFT:** No change. (No explicit case in this trajectory.)
  - **BOTH_RIGHT:** No change. (Observed in step 4: R cards at 5/6 remained unchanged.)
  - **SPLIT:** No change. (Observed in step 7: R cards at 5/6 remained unchanged.)

**Applicability and Unresolved Cases:**
- **K1's SPLIT case:** Not tested in this trajectory; evidence only supports BOTH_LEFT and BOTH_RIGHT.
- **K2's SPLIT case:** Observed to have no effect, but this may vary in other instances.
- **K3's rules:** Limited to BOTH_RIGHT and SPLIT; BOTH_LEFT not tested.

**Citations:**
- Trajectory H20 (steps 1-7) provides evidence for K1, K2, and K3 rules.  
- The terminal reward of 0 indicates the goal was not achieved within the budget, but individual steps may still reflect valid rearrangements.  

**Unresolved Possibilities:**
- K1's SPLIT behavior may differ in other contexts.  
- K2's SPLIT behavior could involve other rearrangements not observed here.  
- K3's rules for BOTH_LEFT may vary.  

This skill describes supported rules based on the trajectory, while acknowledging unresolved cases.
