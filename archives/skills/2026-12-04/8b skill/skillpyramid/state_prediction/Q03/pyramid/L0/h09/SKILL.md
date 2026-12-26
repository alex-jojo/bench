---
name: state-prediction-q03-h09
description: |
  Skill: Color-based Rearrangement Rules for Key Presses
---

### Skill: Color-based Rearrangement Rules for Key Presses

**Supported Rules:**
1. **K1 (Green):**  
   - **BOTH_LEFT** → Splits the two G cards (e.g., moves one to the right half).  
   - **SPLIT** → Moves the left G card to the right half.  
   - **BOTH_RIGHT** → No effect (observed in step 3).  

2. **K2 (Red):**  
   - **BOTH_LEFT** → Splits the two R cards (e.g., moves one to the right half).  
   - **SPLIT** → Moves the left R card to the right half.  
   - **BOTH_RIGHT** → No effect (untested).  

3. **K3 (Blue):**  
   - **SPLIT** → Moves the left B card to the right half.  
   - **BOTH_LEFT** → Splits the two B cards (e.g., moves one to the right half).  
   - **BOTH_RIGHT** → No effect (observed in step 3).  

**Applicability:**  
These rules apply when both cards of the inspected color are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT). The same key and case always use the same rearrangement rule.  

**Unresolved Cases:**  
- **K2 (Red) in BOTH_RIGHT:** No evidence from the trajectory to confirm the effect.  
- **K1 (Green) in SPLIT:** No observed steps to determine the exact behavior.  

**Evidence from Trajectory (H09):**  
- **Step 1 (K1, BOTH_LEFT):** G cards split (positions 3 and 4).  
- **Step 2 (K3, SPLIT):** B card at position 1 moved to position 5.  
- **Step 3 (K3, BOTH_RIGHT):** No change to B cards.  
- **Step 5 (K2, BOTH_LEFT):** R cards split (positions 3 and 4).  

**Note:** The skill is provisional and based on observed patterns. Untested cases (e.g., K2 in BOTH_RIGHT) require further validation.
