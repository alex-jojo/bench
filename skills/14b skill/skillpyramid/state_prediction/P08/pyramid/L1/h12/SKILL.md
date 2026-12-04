---
name: state-prediction-p08-h12
description: |
  Skill: Transition Rules for Glyphs in Instance P08
---

### Skill: Transition Rules for Glyphs in Instance P08

#### **g1 (Glyph g1)**
**Observations:**
- **Step 2:** Clicking **B (g1)** (value 1) toggled **B** (1→0) and **E** (0→1).  
- **Step 5:** Clicking **E (g1)** (value 1) toggled **E** (1→0) **only**.  
- **Step 6:** Clicking **E (g1)** (value 0) toggled **E** (0→1) and **H** (1→0).  

**Inferred Rule:**  
When **g1 is clicked**, first [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value]. Then, if the cell's original value was **1**, toggle the **cell directly below** (if within bounds). If the cell's original value was **0**, toggle the **cell directly below** (if within bounds).  

**Evidence:**  
- Step 2 (B→E) and Step 6 (E→H) support the "cell below" rule for both 1→0 and 0→1.  
- Step 5 (E→E) contradicts this, but may reflect a boundary or edge case (e.g., H was already 1, but toggling it again would revert it).  

**Uncertainty:**  
The behavior of **g1** when clicked on a 1 (e.g., Step 5) is inconsistent with the "cell below" rule. Further data is needed to confirm whether this is an exception or a misinterpretation of the observation.

---

#### **g2 (Glyph g2)**
**Observations:**
- **Step 1:** Clicking **C (g2)** (value 0) toggled **C** (0→1).  
- **Step 4:** Clicking **G (g2)** (value 1) toggled **G** (1→0).  
- **Step 7:** Clicking **C (g2)** (value 1) toggled **C** (1→0).  

**Inferred Rule:**  
When **g2 is clicked**, first [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value]. No additional neighbor toggling occurs.  

**Evidence:**  
All clicks on **g2** resulted in **only the clicked cell toggling**. No neighboring cells changed in any observed step.  

**Uncertainty:**  
No evidence suggests **g2** affects other cells. This rule is consistent with all observations.

---

#### **g3 (Glyph g3)**
**Observations:**
- **Step 3:** Clicking **H (g3)** (value 1) toggled **H** (1→0) and **I** (1→0).  
- **Step 5:** Clicking **H (g3)** (value 0) toggled **H** (0→1) **only**.  
- **Step 8:** Clicking **H (g3)** (value 0) toggled **H** (0→1) and **I** (1→0).  

**Inferred Rule:**  
When **g3 is clicked**, first [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value]. Then, if the cell's original value was **1**, toggle the **cell to the right** (if within bounds). If the cell's original value was **0**, toggle the **cell to the right** (if within bounds).  

**Evidence:**  
- Step 3 (H→I) and Step 8 (H→I) support the "cell to the right" rule for both 1 and 0.  
- Step 5 (H→H) contradicts this, but may reflect a boundary case (e.g., I was 0, and toggling it would have no effect).  

**Uncertainty:**  
The behavior of **g3** when clicked on a 0 (e.g., Step 5) is inconsistent with the "cell to the right" rule. Further data is needed to confirm whether this is an exception or a misinterpretation of the observation.

---

### **Application Procedure**
1. **For g1:**  
   - When clicked, first [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value].  
   - If the original value was **1**, toggle **itself** and the **cell directly below** (if in bounds).  
   - If the original value was **0**, toggle **itself** and the **cell directly below** (if in bounds).  

2. **For g2:**  
   - When clicked, first [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value].  
   - No additional neighbor toggling occurs.  

3. **For g3:**  
   - When clicked, first [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value].  
   - If the original value was **1**, toggle **itself** and the **cell to the right** (if in bounds).  
   - If the original value was **0**, toggle **itself** and the **cell to the right** (if in bounds).  

**Notes:**  
- Apply all changes **simultaneously** using the **original board** state.  
- **Clip at board boundaries** (e.g., no effect for out-of-bounds cells).  
- **Do not trigger chained clicks** (e.g., changes from one click do not affect subsequent clicks in the same step).  

**Unresolved Cases:**  
- **g1** and **g3** may have edge cases where their rules do not apply as inferred. Further observations are required to confirm consistency.
