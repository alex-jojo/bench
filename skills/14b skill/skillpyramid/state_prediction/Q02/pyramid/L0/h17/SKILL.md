---
name: state-prediction-q02-h17
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**
- **K1 (B)**: When the two B cards are **split** (one in positions 1–3, one in 4–6), the **right B** moves to **position 1**, and the **left B** moves to **(original position + 1)**.  
  *Observed in steps 1 and 3 (H17).*
- **K2 (G)**:  
  - **Split**: The **left G** moves to **position 5**, and the **right G** remains.  
    *Observed in step 5 (H17).*  
  - **BOTH_RIGHT**: The **left G** moves to **position 1**, and the **right G** remains.  
    *Observed in step 7 (H17).*  
- **K3 (R)**: When the two R cards are **split**, the **left R** moves to **position 1**, and the **right R** remains.  
  *Observed in steps 2 and 4 (H17).*

**Applicability:**  
- These rules apply to the specific branch (SPLIT, BOTH_LEFT, or BOTH_RIGHT) determined by the positions of the two cards of the inspected color.  
- The rules are **not tested** for **BOTH_LEFT** scenarios (e.g., both B cards in positions 1–3, or both G/R cards in positions 4–6) in this trajectory.

**Unresolved Cases:**  
- **BOTH_LEFT** for any key (e.g., both B cards in positions 1–3, both G cards in positions 1–3, etc.) are **not observed** in the provided trajectory.  
- No evidence rules out alternative explanations for these untested cases.  

**Example:**  
In step 7 (H17), pressing **K2 (G)** with **BOTH_RIGHT** (G68 at 5, G79 at 6) results in G68 moving to position 1, confirming the rule for K2 BOTH_RIGHT.  

This skill generalizes the observed behavior for the given instance.
