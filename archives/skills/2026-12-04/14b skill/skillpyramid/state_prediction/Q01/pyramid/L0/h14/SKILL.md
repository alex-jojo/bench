---
name: state-prediction-q01-h14
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):** When the two red cards are **SPLIT** (one in positions 1-3, one in 4-6), pressing **K1** swaps them.  
  - *Evidence:* Trajectory H14, steps 3 and 5.  
  - *Example:* Before `[R92, G67, B38, R91, B67, G43]` → After `[R91, R92, G67, B38, B67, G43]`.

- **K2 (Blue):** When the two blue cards are **SPLIT**, pressing **K2** swaps them.  
  - *Evidence:* Trajectory H14, steps 2 and 4.  
  - *Example:* Before `[G67, B38, R91, R92, B67, G43]` → After `[G67, B67, R91, R92, B38, G43]`.

**Unresolved Case:**
- **K3 (Green):** The effect of **K3** when the two green cards are **SPLIT** is **untested**.  
  - *Observation:* In trajectory H14, step 1, pressing **K3** on split green cards (`G67` in position 1, `G43` in position 4) resulted in `G43` moving to position 6 and `R92` (a red card) moving to position 4. This does not match the swap pattern seen for K1/K2.  
  - *Possibility:* The rule for **K3** may involve moving the right green card to the end or another unobserved mechanism, but insufficient data confirms this.

**Applicability:**  
- Use **K1** or **K2** to swap split pairs of their respective colors.  
- Avoid assuming **K3**’s behavior without further testing.  

**Unresolved Cases:**  
- Whether **K3**’s action in split scenarios is a swap, move, or other rule remains uncertain.  

*Cited Trajectory:* H14.
