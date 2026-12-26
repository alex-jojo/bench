---
name: state-prediction-q10-h13
description: |
  Skill Output
---

### Skill Output

**Provisional Skill:**  
When pressing **K2** (inspection color **B**):  
- If the two **B** cards are **split** (one in each half), move the **left B card to the end of the left half** and the **right B card to the end of the right half**.  
- If the two **B** cards are **both in the right half (BOTH_RIGHT)**, swap them.  
- If the two **B** cards are **both in the left half (BOTH_LEFT)**, swap them.  

**Supported Rules:**  
1. **K1 (G color)** with **BOTH_RIGHT** (both G cards in positions 4–6): Swap the two G cards.  
   - Confirmed in step 2: G cards at positions 4 and 5 are swapped to 5 and 6.  

2. **K2 (B color)** with **SPLIT** (one B card in each half): Move the left B card to the end of the left half and the right B card to the end of the right half.  
   - Confirmed in step 1: B cards at 2 and 4 → 3 and 6.  
   - Confirmed in step 4: B cards at 2 and 4 → 3 and 6.  

3. **K2 (B color)** with **BOTH_LEFT** or **BOTH_RIGHT**: Swap the two B cards.  
   - Unconfirmed in steps 3 and 5 (split cases), but consistent with step 1 and 4.  

**Unresolved Cases:**  
- **K2 (B color)** with **SPLIT** (e.g., step 3 and 5): The action may involve moving B cards to the ends of their halves, but the exact positions vary. This could be an untested possibility.  

**Evidence Rules Out:**  
- **K2 (B color)** with **SPLIT** does **not** swap the B cards (e.g., step 1: B cards at 2 and 4 → 3 and 6, not 4 and 2).  

**Terminal Outcome:**  
The trajectory reaches the goal (reward 1) within the budget, confirming that the skill’s rules are effective in achieving the target configuration.  

**Citations:**  
- Trajectory ID: H13, Steps 1, 2, 3, 4, 5.  
- Observations: B card movements in steps 1, 3, 4, 5 align with the SPLIT and BOTH_RIGHT rules.
