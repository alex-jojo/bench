---
name: state-prediction-q07-h05
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**
- **K1 (Blue inspection):**  
  - **When branch is SPLIT** (one blue in first half, one in second):  
    Rearrange the queue using the order `[1, 2, 4, 5, 6, 3]`.  
    *Observed in step H05-2 (before: [G40, G72, B75, B87, R22, R81] → after: [G40, G72, B87, R22, R81, B75]).*

- **K2 (Red inspection):**  
  - **When branch is BOTH_RIGHT** (both reds in second half):  
    Rearrange using `[1, 3, 4, 5, 6, 2]`.  
    *Observed in step H05-3 (before: [G40, G72, B87, R22, R81, B75] → after: [G40, B87, R22, R81, B75, G72]).*  
  - **When branch is SPLIT** (one red in first half, one in second):  
    Rearrange using `[5, 1, 2, 3, 4, 6]`.  
    *Observed in step H05-4 (before: [G40, B87, R22, R81, B75, G72] → after: [B75, G40, B87, R22, R81, G72]).*

- **K3 (Green inspection):**  
  - **When branch is BOTH_LEFT** (both greens in first half):  
    Rearrange using `[2, 3, 4, 5, 6, 1]`.  
    *Observed in step H05-1 (before: [R81, G40, G72, B75, B87, R22] → after: [G40, G72, B75, B87, R22, R81]).*

**Unresolved Cases:**  
- **K1:** No evidence for `BOTH_LEFT` or `BOTH_RIGHT` branches.  
- **K2:** No evidence for `BOTH_LEFT` branch.  
- **K3:** No evidence for `SPLIT` or `BOTH_RIGHT` branches.  

**Applicability:**  
These rules apply only to the observed branches in trajectory H05. Other cases require further testing.
