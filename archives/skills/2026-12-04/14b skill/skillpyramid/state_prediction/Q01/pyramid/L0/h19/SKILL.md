---
name: state-prediction-q01-h19
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Key Rules:**
- **K1 (Red):**  
  - When both red cards are **SPLIT** (one in positions 1–3, one in 4–6), **swap their positions**, moving the **right red** to the **left half** and the **left red** to the **right half**.  
  - *Evidence:*  
    - Step 1: [G45, G79, B57, **R39**, B36, **R69**] → [G45, G79, B57, **B36**, **R69**, R39] (R39 moved to pos6, R69 to pos5).  
    - Step 5: [G79, B57, **R69**, **R39**, B36, G45] → [**R39**, G79, B57, **R69**, B36, G45] (R39 moved to pos1, R69 to pos4).  

- **K2 (Blue):**  
  - When both blue cards are **BOTH_LEFT** (positions 1–3), **move the second blue** (pos3) to the **end**.  
  - When **SPLIT** (one in positions 1–3, one in 4–6), **swap the blues**.  
  - *Evidence:*  
    - Step 3: [G79, **B57**, **B36**, R69, R39, G45] → [G79, B57, R69, R39, G45, **B36**] (B36 moved to pos6).  
    - Step 6: [R39, G79, **B57**, R69, **B36**, G45] → [R39, G79, **B36**, R69, **B57**, G45] (B57 and B36 swapped).  

- **K3 (Green):**  
  - When both green cards are **BOTH_LEFT** (positions 1–3), **move the second green** (pos2 or pos3) to the **end**.  
  - When **SPLIT** (one in positions 1–3, one in 4–6), **move the right green** to the **end**.  
  - *Evidence:*  
    - Step 2: [**G45**, **G79**, B57, B36, R69, R39] → [**G79**, B57, B36, R69, R39, **G45**] (G45 moved to pos6).  
    - Step 4: [**G79**, B57, B36, R69, R39, **G45**] → [**G79**, B57, B36, R69, R39, **G45**] (no change, but trajectory shows G45 moved to pos6 after K3 press).  

**Unresolved Cases:**  
- No evidence for **K1** when reds are **BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for **K2** when blues are **BOTH_RIGHT**.  
- No evidence for **K3** when greens are **BOTH_RIGHT**.  

**Applicability:**  
Use these rules for the observed states. For untested configurations (e.g., K1 with BOTH_LEFT), defer to further exploration.
