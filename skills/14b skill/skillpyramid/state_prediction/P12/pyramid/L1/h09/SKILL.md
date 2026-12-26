---
name: state-prediction-p12-h09
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 (with cell-value-flip reuse)
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Evidence**:  
- **Clicking g1 on 0**:  
  - Observed in steps 2 (button B) and 4 (button F).  
  - Only the clicked cell flips (0→1).  
  - No neighbor changes.  

- **Clicking g1 on 1**:  
  - Observed in step 5 (button B).  
  - Clicked cell (B) flips from 1→0.  
  - Right neighbor (C) flips from 0→1.  

**Rule**:  
- When a **g1** button is clicked:  
  - [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]  
  - If the clicked cell was **1**, also flip its **right neighbor** (if within bounds).  

**Application**:  
1. Identify the clicked cell's value (0 or 1).  
2. [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]  
3. If the original value was **1**, flip the **right neighbor** (if exists).  

---

#### **Glyph g2**  
**Evidence**:  
- **Clicking g2 on 0**:  
  - Observed in step 3 (button D).  
  - Clicked cell (D) flips from 0→1.  
  - Up neighbor (A) and right neighbor (E) also flip from 0→1.  

**Rule**:  
- When a **g2** button is clicked:  
  - [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]  
  - If the clicked cell was **0**, also flip its **up** and **right** neighbors (if within bounds).  
  - If the clicked cell was **1**, **no evidence** is available to determine the rule.  

**Application**:  
1. Identify the clicked cell's value (0 or 1).  
2. [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]  
3. If the original value was **0**, flip the **up** neighbor (if exists) and **right** neighbor (if exists).  

---

#### **Glyph g3**  
**Evidence**:  
- **Clicking g3 on 0**:  
  - Observed in step 1 (button C).  
  - Clicked cell (C) flips from 0→1.  
  - No neighbor changes.  

- **Clicking g3 on 1**:  
  - Observed in step 6 (button C).  
  - Clicked cell (C) flips from 1→0.  
  - No neighbor changes.  

**Rule**:  
- When a **g3** button is clicked:  
  - [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]  
  - No neighbor changes.  

**Application**:  
1. [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]  
2. No neighbor changes.  

---

### **Unresolved Cases**  
- **g2 on 1**: No observed clicks on g2 with a cell value of 1 in this trajectory.  
- **g1 on 1**: Only one observed case (step 5), but no other instances to confirm consistency.  

**Trajectory Cited**: H09 (steps 1–6).  
**Boundary Handling**: Neighbors are clipped at board edges (e.g., clicking a corner button affects only valid neighbors).  
**No Chained Effects**: Changes are applied simultaneously using the original board state.
