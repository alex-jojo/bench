---
name: state-prediction-q01-h03
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Key Rules Observed:**

- **K1 (R - Red):**  
  When both red cards are **split** (one in left half [1–3], one in right half [4–6]), the **right red card moves to the front (position 1)**, and the **left red card moves to position 3**.  
  *(Observed in step 3 of trajectory H03: R35 [position 4] → position 1; R9 [position 2] → position 3.)*

- **K2 (B - Blue):**  
  - **Split case:** If both blue cards are split (one in left, one in right), they **swap positions**.  
    *(Observed in step 2 of H03: B59 [position 3] ↔ B33 [position 5].)*  
  - **Both in right half:** The **first blue card in the right half (position 4)** moves to the front (position 1), while the other remains in position 5.  
    *(Observed in step 4 of H03: B33 [position 4] → position 1; B59 stays at position 5.)*

- **K3 (G - Green):**  
  When both green cards are in the **left half** (positions 1–3), the **rightmost green card moves to position 1**, and the **leftmost green card moves to position 6**.  
  *(Observed in step 1 of H03: G62 [position 2] → position 1; G16 [position 1] → position 6.)*

**Unresolved Cases:**  
- No evidence for K1 when both R cards are in the same half (left or right).  
- No evidence for K2 when both B cards are in the left half.  
- No evidence for K3 when both G cards are in the right half or split.  

**Caveats:**  
- These rules apply **only to the observed cases** in H03.  
- The same key and case (e.g., K2 with split) must use the same rule, but untested scenarios remain possible.
