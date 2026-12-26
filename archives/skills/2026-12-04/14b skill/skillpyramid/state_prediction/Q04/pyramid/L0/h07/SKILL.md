---
name: state-prediction-q04-h07
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Observed Rules:**

- **K1 (Red):**  
  - **BOTH_RIGHT** (both red cards in positions 4–6): Swap the **first and last** elements of the queue.  
  - *Evidence:* Trajectory H07, steps 1 and 3.  

- **K3 (Blue):**  
  - **BOTH_LEFT** (both blue cards in positions 1–3): Swap **positions 1 and 2**.  
    - *Evidence:* Trajectory H07, step 2 (before: `[G25, B59, B49]` → after: `[B49, G25, B59]`).  
  - **SPLIT** (one blue card in positions 1–3, the other in 4–6): Swap **positions 4 and 6**.  
    - *Evidence:* Trajectory H07, steps 5 and 7 (e.g., before: `[G99, R35, B59, G25, R54, B49]` → after: `[G99, R35, B59, B49, R54, G25]`).  

- **K2 (Green):**  
  - **BOTH_LEFT** (both green cards in positions 1–3): Swap **positions 2 and 4**.  
    - *Evidence:* Trajectory H07, step 4 (before: `[G99, G25, B59, R35, ...]` → after: `[G99, R35, B59, G25, ...]`).  
  - **SPLIT** (green cards split across halves): *Unobserved in this trajectory.*  

**Unresolved Cases:**  
- **K2 (Green):** No evidence for **SPLIT** or **BOTH_RIGHT** behavior.  
- **K3 (Blue):** No evidence for **BOTH_RIGHT** behavior.  

**Applicability:**  
Use the above rules for their respective cases. Avoid assuming effects for unobserved configurations (e.g., K2 with SPLIT, K3 with BOTH_RIGHT).  

**Trajectory ID:** H07.
