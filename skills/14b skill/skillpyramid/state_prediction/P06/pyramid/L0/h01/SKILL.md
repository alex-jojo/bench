---
name: state-prediction-p06-h01
description: |
  Skill: Transition Rules for Glyphs in Instance P06
---

### Skill: Transition Rules for Glyphs in Instance P06

#### **g1: Flip self and right neighbor when clicked cell is 1**  
**Evidence**:  
- **Trajectory H01, Step 2**: Clicking **G** (glyph g1, value 1) flipped **G** and its right neighbor **H** (from `110010001` → `110010001` → `110010001`? Wait, correction:  
  - **Before**: G=1, H=1 → **After**: G=0, H=0.  
  - This matches flipping self (G) and right neighbor (H) when clicked cell is 1.  

**Application**:  
When a **g1** cell is clicked and its value is **1**, flip the cell and its **right neighbor** (if in bounds).  

---

#### **g2: Always flip self and left neighbor**  
**Evidence**:  
- **Trajectory H01, Step 1**: Clicking **C** (glyph g2, value 1) flipped **C** and left neighbor **B** (from `101010111` → `110010111`).  
- **Step 4**: Clicking **C** (glyph g2, value 0) flipped **C** and **B** (from `110110001` → `101110001`).  
- **Step 6**: Clicking **A** (glyph g2, value 1) flipped **A** (no left neighbor to flip).  

**Application**:  
When a **g2** cell is clicked, always flip the cell and its **left neighbor** (if in bounds).  

---

#### **g3: Flip self when clicked cell is 0**  
**Evidence**:  
- **Trajectory H01, Step 3**: Clicking **D** (glyph g3, value 0) flipped **D** (from `110010001` → `110110001`).  
- **Step 5**: Clicking **B** (glyph g3, value 0) flipped **B** (from `101110001` → `111110001`).  

**Unresolved Case**:  
No data exists for **g3** when clicked cell is **1**.  

**Application**:  
When a **g3** cell is clicked and its value is **0**, flip the cell. If the cell is **1**, the effect is **unknown** based on the provided data.  

---

### Summary of Applicability  
- **g1** and **g3** have **conditional** rules based on the clicked cell's original value.  
- **g2** has a **universal** rule (always flip self and left neighbor).  
- **Unresolved**: Behavior of **g1** (when clicked cell is 0) and **g3** (when clicked cell is 1).  
- **Boundary Handling**: Neighbors outside the grid are ignored.  
- **Simultaneous Updates**: All changes occur based on the original board state before the click.  

This skill applies to **any 3x3 board** with the same glyph layout and transition rules.
