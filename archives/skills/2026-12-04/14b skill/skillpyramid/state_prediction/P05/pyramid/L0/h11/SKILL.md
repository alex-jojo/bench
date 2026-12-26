---
name: state-prediction-p05-h11
description: |
  Skill for Instance P05
---

### Skill for Instance P05

#### Glyph g1
**Observed Rule:**  
Clicking a **g1** cell when it is **1** flips the clicked cell and the cell **directly below** it. If the clicked cell is **0**, the behavior is **untested**, as no such case was observed in the trajectory.  

**Evidence:**  
- **Step 1:** Clicking **B** (g1, value 1) flipped **B** (from 1→0) and **E** (from 0→1).  
- **Step 2:** Clicking **F** (g1, value 1) flipped **F** (from 1→0) and **I** (from 1→0).  

**Application:**  
To apply this rule, check the value of the clicked **g1** cell. If it is **1**, flip the clicked cell and the cell directly below (if within bounds). If the cell is **0**, the rule is **not confirmed**.  

---

#### Glyph g2
**Observed Rule:**  
Clicking a **g2** cell when it is **1** flips the clicked cell and the cell **directly to the right**. If the clicked cell is **0**, the behavior is **untested**.  

**Evidence:**  
- **Step 3:** Clicking **G** (g2, value 1) flipped **G** (from 1→0) and **H** (from 1→0).  
- **Step 5:** Clicking **G** (g2, value 1) flipped **G** (from 1→0) but **H** remained unchanged (conflict with earlier evidence).  

**Application:**  
To apply this rule, check the value of the clicked **g2** cell. If it is **1**, flip the clicked cell and the cell to the right (if within bounds). The discrepancy in **Step 5** suggests this rule may not be universally reliable, but it is the best-supported hypothesis.  

---

#### Glyph g3
**Observed Rule:**  
Clicking a **g3** cell when it is **1** flips the clicked cell and the cell **directly to the right**. If the clicked cell is **0**, the behavior is **untested**.  

**Evidence:**  
- **Step 4:** Clicking **D** (g3, value 1) flipped **D** (from 1→0) and **E** (from 1→0).  
- **Step 7:** Clicking **I** (g3, value 1) flipped **G** (from 1→0) but **I** remained unchanged (conflict with earlier evidence).  

**Application:**  
To apply this rule, check the value of the clicked **g3** cell. If it is **1**, flip the clicked cell and the cell to the right (if within bounds). The discrepancy in **Step 7** indicates uncertainty, but this is the most consistent pattern observed.  

---

### Summary of Uncertainties  
- **g1 (0):** No observed cases where a **g1** cell was **0** and clicked.  
- **g2 (0):** No observed cases where a **g2** cell was **0** and clicked.  
- **g3 (0):** No observed cases where a **g3** cell was **0** and clicked.  
- **g2 and g3:** Conflicting results in **Step 5** (g2) and **Step 7** (g3) suggest that the rules may depend on additional factors (e.g., neighboring cell states), but these are not confirmed by the data.  

This skill applies to the observed trajectory but may require refinement with additional data.
