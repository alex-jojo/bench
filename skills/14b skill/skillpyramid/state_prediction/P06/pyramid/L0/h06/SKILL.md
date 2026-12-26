---
name: state-prediction-p06-h06
description: |
  Skill: State Transition Rules for Glyphs in Instance P06
---

### Skill: State Transition Rules for Glyphs in Instance P06

#### **Glyph g1**
- **Rule**:  
  - When a **g1** cell is clicked and its value is **0**, flip **only the clicked cell** (self-only).  
  - When a **g1** cell is clicked and its value is **1**, flip **the clicked cell and its right neighbor**.  

- **Evidence**:  
  - **Step 1**: Clicking **I (g1, value 0)** flipped **I** from 0→1.  
  - **Step 4**: Clicking **G (g1, value 1)** flipped **G** (1→0) and **H** (1→0).  

- **Application**:  
  - For a **g1** cell, check its pre-click value. If **0**, flip only itself. If **1**, flip itself and the cell to its right (if in bounds).  

---

#### **Glyph g3**
- **Rule**:  
  - When a **g3** cell is clicked and its value is **0**, flip **only the clicked cell** (self-only).  
  - When a **g3** cell is clicked and its value is **1**, **no evidence** is available to determine the effect.  

- **Evidence**:  
  - **Step 2**: Clicking **F (g3, value 0)** flipped **F** from 0→1.  
  - **Step 3**: Clicking **D (g3, value 0)** flipped **D** from 0→1.  

- **Application**:  
  - For a **g3** cell, check its pre-click value. If **0**, flip only itself. If **1**, the rule is **unknown** based on this trajectory.  

---

#### **Glyph g2**
- **Rule**:  
  - **No evidence** is available to determine the transition rules for **g2** in this trajectory.  

- **Evidence**:  
  - None of the clicked buttons in this trajectory were **g2** (buttons A, C, H).  

- **Application**:  
  - Insufficient data to infer rules for **g2**. Further observations are required.  

---

### Summary  
This skill applies to the **P06** instance. Rules for **g1** are fully determined, **g3** is partially determined (only for 0-value clicks), and **g2** remains unknown. Use these rules to predict board states for future clicks, noting uncertainties where applicable.
