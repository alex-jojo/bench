---
name: state-prediction-q03-h04
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Observed Rules:**
- **K1 (G):** When both G cards are **SPLIT** (one in positions 1-3, one in 4-6), **swap positions 1 and 3**.  
  *Evidence:* Step 2 of H04: `["G47", "B59", "R13", ...]` → `["R13", "B59", "G47", ...]`.

- **K2 (R):** When both R cards are **SPLIT**, **swap positions 1 and 3**.  
  *Evidence:* Step 4 of H04: `["B59", "G47", "R14", ...]` → `["R14", "B59", "G47", ...]`.

- **K3 (B):** When both B cards are **SPLIT**, **rotate the entire queue left by one** (move first element to end).  
  *Evidence:* Steps 1 and 3 of H04:  
  - Step 1: `["G55", "G47", "B59", ...]` → `["G47", "B59", "R13", ...]` (first element `G55` moved to end).  
  - Step 3: `["R13", "B59", "G47", ...]` → `["B59", "G47", "R14", ...]` (first element `R13` moved to end).

**Unresolved Cases:**  
- **BOTH_LEFT** or **BOTH_RIGHT** for any key (no trajectory data tests these scenarios).  
- No evidence of interactions when the same key is pressed with the same split configuration in different states (but problem statement confirms same rule applies).

**Applicability:**  
Use the above rules when the inspected color’s cards are **SPLIT**. For **BOTH_LEFT** or **BOTH_RIGHT**, no action is inferred from this data.
