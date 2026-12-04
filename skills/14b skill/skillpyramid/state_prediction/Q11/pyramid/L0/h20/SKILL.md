---
name: state-prediction-q11-h20
description: |
  Skill for Instance Q11
---

### Skill for Instance Q11

**Supported Rules:**
- **K1 (R):** When both red cards are in the **right half** (positions 4–6), swap positions **2 and 5**.  
  - Observed in step 3 of trajectory H20: both R cards (R52, R62) were in positions 5–6. After pressing K1, positions 2 (B60) and 5 (R52) swapped.

- **K2 (G):** When both green cards are in the **right half** (positions 4–6), rotate the queue **left by one** (each element shifts left, first element moves to end).  
  - Observed in step 1 of trajectory H20: both G cards (G9, G17) were in positions 4–5. After pressing K2, the queue rotated left: [R62, B80, B60, G9, G17, R52] → [B80, B60, G9, G17, R52, R62].

- **K3 (B):**  
  - If both blue cards are in the **left half** (positions 1–3), swap positions **1 and 4**.  
    - Observed in step 2 of H20: both B cards (B80, B60) were in positions 1–2. After pressing K3, positions 1 (B80) and 4 (G17) swapped.  
  - If both blue cards are in the **right half** (positions 4–6), swap positions **3 and 6**.  
    - Observed in step 4 of H20: both B cards (B80, B60) were in positions 4–5. After pressing K3, positions 3 (G9) and 6 (R62) swapped.

**Unresolved Cases:**  
- **Split cases** (one card in left half, one in right half) for any key are **untested**.  
- The effect of keys when their inspected color is not in the queue (though this instance ensures all colors occur twice).  

**Applicability:**  
These rules apply to the observed configurations in trajectory H20. They are **not generalized** beyond the tested cases.
