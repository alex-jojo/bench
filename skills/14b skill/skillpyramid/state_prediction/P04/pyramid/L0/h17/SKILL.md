---
name: state-prediction-p04-h17
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### Glyph g1
**Evidence**:  
- Clicking **D** (g1, value 0) flipped **D** and **E** (right neighbor).  
- Clicking **D** (g1, value 0) again flipped **D** and **E** again.  

**Rule**:  
When a **g1** button is clicked and its value is **0**, it flips the **clicked cell** and its **right neighbor** (if within bounds).  

**Application**:  
- Identify the clicked cell's value.  
- If **0**, flip the clicked cell and its right neighbor (if exists).  
- If **1**, no observed behavior (rule not established in this trajectory).  

**Uncertainty**:  
No cases where a **g1** button was clicked while its value was **1**. The rule for this scenario is unknown.

---

#### Glyph g2
**Evidence**:  
- Clicking **F** (g2, value 0) flipped **F** only.  
- Clicking **H** (g2, value 1) flipped **H** and **I** (right neighbor).  

**Rule**:  
When a **g2** button is clicked:  
- If its value is **0**, flip **only the clicked cell**.  
- If its value is **1**, flip the **clicked cell** and its **right neighbor** (if within bounds).  

**Application**:  
- Check the clicked cell's value.  
- Apply the corresponding flip rule based on its value.  

**Uncertainty**:  
No cases where a **g2** button was clicked while its value was **1** in earlier steps (e.g., if a **g2** button was **1** and clicked before step 4). The rule for **g2** on **1** is confirmed by step 4 but requires validation against other scenarios.

---

#### Glyph g3
**Evidence**:  
- Clicking **C** (g3, value 0) flipped **C** and **B** (left neighbor).  
- Clicking **A** (g3, value 0) flipped **A** only (no left neighbor).  

**Rule**:  
When a **g3** button is clicked and its value is **0**, it flips the **clicked cell** and its **left neighbor** (if within bounds).  

**Application**:  
- Identify the clicked cell's value.  
- If **0**, flip the clicked cell and its left neighbor (if exists).  
- If **1**, no observed behavior (rule not established in this trajectory).  

**Uncertainty**:  
No cases where a **g3** button was clicked while its value was **1**. The rule for this scenario is unknown.  

---

### Summary of Observed Rules
- **g1**: Flips self and right neighbor on **0**.  
- **g2**: Flips self only on **0**, self and right neighbor on **1**.  
- **g3**: Flips self and left neighbor on **0**.  

**Unresolved Cases**:  
- **g1** and **g3** when clicked on **1**.  
- **g2** when clicked on **1** in scenarios not observed in this trajectory.  

**Application**: Use the above rules for known cases; avoid assumptions for unresolved scenarios.
