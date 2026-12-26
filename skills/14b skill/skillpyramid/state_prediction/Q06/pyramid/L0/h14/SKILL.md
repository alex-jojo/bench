---
name: state-prediction-q06-h14
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Key Rules:**

1. **K1 (Inspects G):**  
   - **When both G cards are in the right half (positions 4–6):**  
     Pressing K1 swaps positions **1** and **3** in the left half (positions 1–3).  
     *Example:* Trajectory H14, steps 1–2.  

2. **K3 (Inspects R):**  
   - **When both R cards are in the left half (positions 1–3):**  
     Pressing K3 swaps positions **1** and **5**.  
     *Example:* Trajectory H14, step 5.  
   - **When R cards are split (one in left, one in right):**  
     Pressing K3 rotates the queue **left by one** (each element shifts left, last element moves to first).  
     *Example:* Trajectory H14, steps 3–4 and 6.  

**Unresolved Cases:**  
- K1 behavior when G cards are split or both in the left half.  
- K3 behavior when both R cards are in the right half (positions 4–6).  

**Applicability:**  
These rules apply to the observed states in trajectory H14. Other cases require further testing.
