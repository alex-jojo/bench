---
name: state-prediction-q03-h05
description: |
  Skill: Rearrangement Rules for Keys Based on Card Positions
---

### Skill: Rearrangement Rules for Keys Based on Card Positions

**Supported Rules:**

1. **Key K1 (G):**
   - **Case: SPLIT** (one G card in first half, one in second half): Move the **left G card to position 3**.
   - **Case: BOTH_LEFT** (both G cards in positions 1–3): Not explicitly tested in the trajectory. 
   - **Case: BOTH_RIGHT** (both G cards in positions 4–6): Not explicitly tested in the trajectory.

2. **Key K2 (R):**
   - **Case: BOTH_LEFT** (both R cards in positions 1–3): Move both R cards **right by one position** (e.g., positions 1 and 3 → 2 and 4).
   - **Case: SPLIT** (one R card in first half, one in second half): Not explicitly tested in the trajectory.
   - **Case: BOTH_RIGHT** (both R cards in positions 4–6): Not explicitly tested in the trajectory.

3. **Key K3 (B):**
   - **Case: SPLIT** (one B card in first half, one in second half): Move the **left B card to position 6**.
   - **Case: BOTH_LEFT** (both B cards in positions 1–3): Not explicitly tested in the trajectory.
   - **Case: BOTH_RIGHT** (both B cards in positions 4–6): Not explicitly tested in the trajectory.

**Applicability and Observations:**
- **K1 (G) SPLIT Rule**: Confirmed in **Step 2** (G cards at positions 1 and 6 → G22 moves to position 3). 
- **K2 (R) BOTH_LEFT Rule**: Confirmed in **Step 1** (R cards at positions 1 and 3 → R76 and R33 move to positions 2 and 4).
- **K3 (B) SPLIT Rule**: Confirmed in **Step 3** (B cards at positions 1 and 5 → B43 moves to position 6).
- **Unresolved Cases**: 
  - **K1 (G) SPLIT** in **Step 4** (G cards at positions 2 and 5) showed no change to G positions, but R cards swapped. This suggests either an untested rule or a possible error in the trajectory. 
  - Other cases (BOTH_LEFT/BOTH_RIGHT for all keys) remain untested in the provided data.

**Unresolved Possibilities:**
- The **K1 (G) SPLIT** rule may have exceptions or additional logic (e.g., swapping with other cards) not captured in the given steps. 
- The **K1 (G) SPLIT** in Step 4 might involve an interaction with other card types (e.g., R cards), though this contradicts the stated behavior of key actions. 

**Evidence-Based Rules:**
- Rules for **K1 (G) SPLIT**, **K2 (R) BOTH_LEFT**, and **K3 (B) SPLIT** are supported by observed transitions. 
- Other cases remain untested and require further exploration. 

**Citations:**
- **Step 1**: K2 (R) BOTH_LEFT → R cards shifted right.
- **Step 2**: K1 (G) SPLIT → G22 moved to position 3.
- **Step 3**: K3 (B) SPLIT → B43 moved to position 6.
- **Step 4**: K1 (G) SPLIT → No clear effect on G cards, but R cards swapped (untested scenario). 

This skill provides a foundation for applying key actions based on card positions, while acknowledging unresolved cases that require additional data.
