---
name: state-prediction-p02-h01
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3
---

### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Evidence:**  
- Clicking **F** (g1, value 1) in step 4 flipped **F**, **D** (above), and **I** (below).  
- Clicking **A** (g1, value 1) in step 5 only flipped **A** itself.  

**Rule:**  
When a **g1** cell is clicked:  
- **If the clicked cell is 1**, it flips the **cell itself**, **the cell above**, and **the cell below** (if in bounds).  
- **Uncertainty:** The rule for g1 is ambiguous due to conflicting observations. Clicking A (edge case) did not flip the cell below (D), while clicking F (central case) did. This suggests position-dependent behavior or potential observation errors.  

**Application:**  
For a new click on a **g1** cell:  
1. Check the clicked cell's value.  
2. If it is **1**, flip the **cell itself**, **above**, and **below** (clip at boundaries).  
3. If it is **0**, no effect (no evidence of such a case).  

---

#### **Glyph g2**  
**Evidence:**  
- Clicking **E** (g2, value 1) in step 1 flipped **E** itself, with no effect on neighbors.  

**Rule:**  
When a **g2** cell is clicked:  
- **If the clicked cell is 1**, it flips **only the cell itself**.  
- **If the clicked cell is 0**, no effect (no evidence of such a case).  

**Application:**  
For a new click on a **g2** cell:  
1. Check the clicked cell's value.  
2. If it is **1**, flip **only the cell itself**.  
3. If it is **0**, do nothing.  

---

#### **Glyph g3**  
**Evidence:**  
- Clicking **G** (g3, value 1) in step 3 flipped **G** and **H** (right neighbor).  
- Clicking **I** (g3, value 1) in step 2 flipped **I** itself (no right neighbor).  

**Rule:**  
When a **g3** cell is clicked:  
- **If the clicked cell is 1**, it flips **the cell itself** and **the right neighbor** (if in bounds).  

**Application:**  
For a new click on a **g3** cell:  
1. Check the clicked cell's value.  
2. If it is **1**, flip **the cell itself** and **the right neighbor** (if it exists).  
3. If it is **0**, no effect (no evidence of such a case).  

---

### **Unresolved Cases**  
- **g1** rules are uncertain due to conflicting edge-case behavior (A vs. F).  
- No evidence for **g1** or **g2** when clicked on **0**.  
- No evidence for **g3** when clicked on **0**.  

**Trajectory References:**  
- **g1**: Steps 4 (F) and 5 (A) in H01.  
- **g2**: Step 1 (E) in H01.  
- **g3**: Steps 2 (I) and 3 (G) in H01.  

This skill applies to the given instance and similar boards, assuming the observed rules generalize. Edge cases and untested conditions (e.g., clicking 0) require further data.
