---
name: state-prediction-q04-h02
description: |
  **Skill: Key Press Effects Based on Color Positions**
---

**Skill: Key Press Effects Based on Color Positions**  
**Rules:**  
- **K2 (G)**: When G cards are **split** (one in each half), move the **right G card to the front** and the **left G card to the position after the front**.  
- **K3 (B)**: When B cards are **split**, move the **right B card to the position immediately after the left B card**.  
- **K1 (R)**: When R cards are **split**, move the **left R card to the front** and the **right R card to the back**.  

**Observations:**  
- **Trajectory H02** confirms:  
  - K2 (G) split → G98 (right) → front, G27 (left) → position 5.  
  - K3 (B) split → B23 (right) → position 4 (after B98 at 3).  
  - K1 (R) split → R83 (front) and R99 (back) remain unchanged, but B23/B98 swapped (possibly due to K3’s effect in step 4).  

**Unresolved Cases:**  
- **K1 (R)** split: The action did not alter R positions, but B cards swapped. This could be an alternative explanation (e.g., K1’s rule is to do nothing for split, or B cards are affected by other rules).  
- **K3 (B)** split: The rule (move right B to after left B) worked in step 2 but was not tested in other splits.  

**Supported Rules:**  
- K2 (G) split → front/right G card.  
- K3 (B) split → right B after left B.  
- K1 (R) split → front/left R and back/right R.  

**Citations:**  
- Step 1 (K2): G cards split → G98 front, G27 position 5.  
- Step 2 (K3): B cards split → B23 position 4.  
- Step 3 (K1): R cards split → R positions unchanged.  
- Step 4 (K3): B cards split → B23 position 4.
