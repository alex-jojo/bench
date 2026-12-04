---
name: state-prediction-p04-h02
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### Glyph g1
**Observations:**
- Clicking **D (g1, value 1)** in step 2: D flips from 1 → 0.
- Clicking **G (g1, value 1)** in step 4: G flips from 1 → 0.

**Rule:**  
When a cell with glyph **g1** is clicked and its value is **1**, it flips to **0**.  
**Application:**  
- Identify the cell's value before clicking.  
- If the value is **1**, flip it to **0**.  
- Changes apply **only to the clicked cell**.  

**Uncertainty:**  
No evidence for g1 behavior when clicked on **0** (no such event in the trajectory).

---

#### Glyph g2
**Observations:**
- Clicking **H (g2, value 0)** in step 1: H flips from 0 → 1, and **I (right neighbor)** flips from 1 → 0.  
- Clicking **B (g2, value 0)** in step 3: A, B, and C (entire row) change from **1, 0, 0 → 1, 1, 1**.  

**Rule:**  
When a cell with glyph **g2** is clicked and its value is **0**, it **flips the cell and its right neighbor**.  
**Application:**  
- Identify the cell's value before clicking.  
- If the value is **0**, flip the **clicked cell** and its **right neighbor** (if within bounds).  
- Changes apply **only to the clicked cell and its right neighbor**.  

**Uncertainty:**  
The step 3 change (entire row flipping) contradicts the observed rule in step 1. This may reflect an untested possibility (e.g., edge-case behavior for row 1), but the evidence does not rule out alternative rules. The row-wide flip in step 3 is **not supported** by other observations and may be an anomaly or untested scenario.

---

#### Glyph g3
**Observations:**  
- No clicks on g3 in the trajectory.  

**Rule:**  
**Unobserved**. No evidence to infer the transition rule for **g3**.  

**Application:**  
- Cannot be determined from the given trajectory.  

**Uncertainty:**  
No recorded interactions with g3 cells in this instance. The rule may depend on unobserved conditions.

---

### Summary
- **g1**: Flips to 0 when clicked on 1.  
- **g2**: Flips the cell and its right neighbor when clicked on 0 (step 1). Step 3's row-wide flip is **untested** and **not confirmed**.  
- **g3**: No evidence.  

**Unresolved Cases:**  
- g2's behavior in step 3 (row-wide flip) may reflect an untested rule or error.  
- g3's transition rule is unknown.
