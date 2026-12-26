---
name: state-prediction-q06-h11
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**
- **K3 (R):** When the two red cards are **split** (one in positions 1–3, one in 4–6), pressing K3 moves the **left red card** to position 3 and the **right red card** to position 5.  
  - *Observed in H11, Step 1*: Initial red cards at positions 2 and 4 → after press, at positions 3 and 5.

- **K1 (G):** When both green cards are in the **left half** (positions 1–3), pressing K1 moves the **second green card** (position 3) to the **end** (position 6).  
  - *Observed in H11, Step 2*: Green cards at positions 2 and 3 → after press, G23 moves to position 6.

- **K2 (B):** When blue cards are **split**, pressing K2 moves the **left blue card** to the **end** (position 6) and the **right blue card** to position 3. If split again later, the **left blue card** moves to position 2 and the **right blue card** moves to position 5.  
  - *Observed in H11, Steps 3–4*:  
    - Step 3: Blue cards at 1 and 4 → B85 moves to 6, B4 to 3.  
    - Step 4: Blue cards at 3 and 6 → B4 moves to 2, B85 to 5.

**Applicability:**  
- These rules apply only to the specific observed states in H11.  
- **Unresolved cases:**  
  - Effects of K3 when red cards are **both left** or **both right**.  
  - Effects of K1 when green cards are **both right**.  
  - Effects of K2 when blue cards are **both left** or **both right**.  

**Note:** The trajectory does not confirm general rules (e.g., "always" or "never") due to limited observations. Alternative explanations for untested scenarios remain possible.
