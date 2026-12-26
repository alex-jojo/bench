---
name: state-prediction-q03-h13
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Supported Rules:**

- **K1 (Green):**  
  - **SPLIT** (one Green card in left half, one in right half): Swap **positions 1 and 3**.  
    *Observed in step 2 of trajectory H13.*

- **K2 (Red):**  
  - **BOTH_RIGHT** (both Red cards in right half): Swap **positions 2 and 6**.  
    *Observed in step 1 of trajectory H13.*  
  - **BOTH_LEFT** (both Red cards in left half): Swap **positions 1 and 6**, and **positions 2 and 3**.  
    *Observed in step 5 of trajectory H13.*

- **K3 (Blue):**  
  - **BOTH_LEFT** (both Blue cards in left half): Swap **positions 3 and 5**.  
    *Observed in step 3 of trajectory H13.*

**Applicability:**  
These rules apply when the respective key is pressed and the target color cards are in the specified configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT). The same key and case always use the same rearrangement rule.

**Unresolved Cases:**  
- **K1 (Green):** Effects for **BOTH_LEFT** and **BOTH_RIGHT** configurations are untested.  
- **K2 (Red):** Effects for **SPLIT** configuration are untested.  
- **K3 (Blue):** Effects for **BOTH_RIGHT** and **SPLIT** configurations are untested.  

**Note:** A single example cannot establish an "always" or "never" rule. Alternative explanations for untested cases remain possible.
