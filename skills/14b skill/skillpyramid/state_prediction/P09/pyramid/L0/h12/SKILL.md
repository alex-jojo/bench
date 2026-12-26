---
name: state-prediction-p09-h12
description: |
  Skill for Instance P09
---

### Skill for Instance P09

#### Glyph g1
**Rule**: When a cell with glyph **g1** is clicked and its original value is **0**, it **flips itself**. If the original value is **1**, the effect is **not observed** in the provided trajectory.  
**Evidence**:  
- **Step 1**: Clicking **E (g1, 0)** flipped **E** from 0 to 1. No neighbors changed.  
- **Step 7**: Clicking **I (g1, 0)** flipped **I** from 0 to 1. No neighbors changed.  
**Application**:  
- If a **g1** cell is **0**, flip it.  
- If a **g1** cell is **1**, no change is inferred from the data (unresolved case).  

---

#### Glyph g2
**Rule**: When a cell with glyph **g2** is clicked and its original value is **0**, it **flips itself** and its **up neighbor** (if it exists). If the original value is **1**, the effect is **not observed** in the provided trajectory.  
**Evidence**:  
- **Step 2**: Clicking **F (g2, 0)** flipped **F** (from 0 to 1) and its **up neighbor C** (from 0 to 1).  
- **Step 3**: Clicking **A (g2, 0)** flipped **A** (from 0 to 1). No up neighbor exists (top-left corner), so only **A** changed.  
**Application**:  
- If a **g2** cell is **0**, flip it and its **up neighbor** (if in bounds).  
- If a **g2** cell is **1**, no change is inferred from the data (unresolved case).  

---

#### Glyph g3
**Rule**: When a cell with glyph **g3** is clicked, it **flips itself** regardless of its original value (**0** or **1**).  
**Evidence**:  
- **Step 4**: Clicking **G (g3, 0)** flipped **G** (from 0 to 1). No neighbors changed.  
- **Step 5**: Clicking **B (g3, 0)** flipped **B** (from 0 to 1). No neighbors changed.  
- **Step 6**: Clicking **G (g3, 1)** flipped **G** (from 1 to 0). No neighbors changed.  
**Application**:  
- Always flip the **g3** cell itself, regardless of its original value.  

---

### Summary of Applicability and Uncertainties
- **g1** and **g2** have **unresolved cases** when clicked on **1** (no data).  
- **g3** has a **complete rule** for both **0** and **1**.  
- Rules apply **independently of board boundaries** and **do not trigger chained clicks**.  
- **Trajectory H12** confirms the rules for **g1**, **g2**, and **g3** as described.  

This skill can be applied to predict board states for new configurations with the same glyphs.
