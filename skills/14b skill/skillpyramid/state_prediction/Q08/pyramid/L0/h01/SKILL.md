---
name: state-prediction-q08-h01
description: |
  Skill for Instance Q08
---

```markdown
### Skill for Instance Q08

**Supported Rules:**

- **K2 (R):**
  - **SPLIT** (one red in left half, one in right): Move the left red card to position 2 and the right red card to position 4.  
    *Observed in steps H01-3 and H01-5.*

- **K3 (B):**
  - **SPLIT** (one blue in left half, one in right): Move the left blue card to position 4 and the right blue card to position 1.  
    *Observed in step H01-4.*
  - **BOTH_LEFT** (both blue cards in left half): Swap positions 2 and 6.  
    *Observed in step H01-6.*

- **K1 (G):**  
  - **BOTH_RIGHT** (both green cards in right half): The action appears to move a non-green card from the right half to the front, but this pattern is not consistently confirmed across examples.  
    *Observed in steps H01-1 and H01-2, but lacks a clear deterministic rule due to inconsistent outcomes.*

**Unresolved Cases:**  
- The exact rule for **K1 (G)** when both green cards are in the right half remains ambiguous. The observed shifts (e.g., moving B94 or G55 to front) do not align with a clear pattern. Further examples are needed to confirm.

**Trajectory Evidence:**  
- **H01-3, H01-5:** K2's SPLIT rule consistently moves red cards to positions 2 and 4.  
- **H01-4, H01-6:** K3's SPLIT and BOTH_LEFT rules are confirmed.  
- **H01-1, H01-2:** K1's BOTH_RIGHT behavior requires further validation.
```
