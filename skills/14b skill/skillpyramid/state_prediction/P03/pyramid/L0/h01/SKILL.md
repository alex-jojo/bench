---
name: state-prediction-p03-h01
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1
**Observed Rule:**  
Clicking a g1 cell toggles its value from **1 to 0**. If the cell is **0**, no change occurs.  

**Evidence:**  
- **Step 3:** Clicking **I (g1, value 1)** changed it to **0** (from `010101111` → `010101110`).  
- **Step 5:** Clicking **H (g1, value 0)** had **no effect** (from `011101101` → `011101101`).  

**Application:**  
- When clicking a g1 cell:  
  - If its value is **1**, toggle to **0**.  
  - If its value is **0**, leave unchanged.  

**Uncertainty:**  
No evidence for toggling **0 → 1**. This rule applies only to the observed case of **1 → 0**.

---

## Glyph g2
**Observed Rule:**  
Clicking a g2 cell toggles its value from **0 to 1**. The effect of clicking a **1** is **untested**.  

**Evidence:**  
- **Step 4:** Clicking **C (g2, value 0)** changed it to **1** (from `010101110` → `011101110`).  

**Application:**  
- When clicking a g2 cell:  
  - If its value is **0**, toggle to **1**.  
  - If its value is **1**, **no change is observed** (untested).  

**Uncertainty:**  
No data for toggling **1 → 0**. The rule for **1 → 0** remains **unconfirmed**.

---

## Glyph g3
**Observed Rule:**  
Clicking a g3 cell toggles its value (from **0 to 1** or **1 to 0**). In one case, clicking a **0** also toggled a **neighboring cell** (cell above).  

**Evidence:**  
- **Step 1:** Clicking **E (g3, value 1)** toggled it to **0** (from `010111011` → `010101011`).  
- **Step 2:** Clicking **G (g3, value 0)** toggled it to **1** (from `010101011` → `010101111`).  
- **Step 6:** Clicking **G (g3, value 0)** toggled **D (cell above)** from **1 to 0** (from `011101001` → `011001001`).  

**Application:**  
- When clicking a g3 cell:  
  - Toggle the **clicked cell** (value **0 → 1** or **1 → 0**).  
  - If the clicked cell is **0** and in **column 1**, also toggle the **cell above** (if within bounds).  

**Uncertainty:**  
- The **neighboring cell toggle** in step 6 is unexplained and may not be generalizable. The rule for **1 → 0** toggles is supported, but the **extra effect** on the cell above is **untested** and may depend on position or other conditions.  

---

## Summary
- **g1** and **g2** have consistent rules for toggling **0 → 1** or **1 → 0** based on observed values.  
- **g3** toggles the clicked cell, but an additional effect on a **neighboring cell** (cell above) was observed in one case. This may indicate position-dependent rules or a special condition.  
- All rules apply **independently of the goal** and are based on **pre-click values**. Changes are applied **simultaneously** using the original board state.
