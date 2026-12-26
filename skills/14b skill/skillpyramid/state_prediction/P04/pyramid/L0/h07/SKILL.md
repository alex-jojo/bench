---
name: state-prediction-p04-h07
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### Glyph g1
**Rule:** Clicking a `g1` cell flips the cell itself, regardless of its original value (0 or 1). No neighbors are affected.  
**Evidence:**  
- **Step 1:** Clicking D (g1) on 0 flipped D from 0→1.  
- **Step 4:** Clicking D (g1) on 1 flipped D from 1→0.  
- **Step 7:** Clicking I (g1) on 0 flipped I from 0→1.  
**Application:** When a `g1` cell is clicked, toggle its value (0↔1) independently of neighbors.  

---

#### Glyph g2
**Rule:** Clicking a `g2` cell flips the cell itself, regardless of its original value (0 or 1). No neighbors are affected.  
**Evidence:**  
- **Step 2:** Clicking H (g2) on 1 flipped H from 1→0.  
- **Step 5:** Clicking F (g2) on 0 flipped F from 0→1.  
- **Step 8:** Clicking F (g2) on 1 flipped F from 1→0.  
**Application:** When a `g2` cell is clicked, toggle its value (0↔1) independently of neighbors.  

---

#### Glyph g3
**Rule:** Clicking a `g3` cell when it is **0** flips the cell and its **left neighbor** (if the neighbor exists). When clicked on **1**, the effect is **unobserved** in the provided trajectory.  
**Evidence:**  
- **Step 3:** Clicking A (g3) on 0 flipped A from 0→1 (no left neighbor, so only A changed).  
- **Step 6:** Clicking E (g3) on 0 flipped E from 0→1 and its left neighbor D from 0→1.  
**Application:**  
- If a `g3` cell is clicked and its original value is **0**, flip the cell and its **left neighbor** (if within bounds).  
- If the cell is on the **left edge** (e.g., A, D, G), only the cell itself is flipped.  
- **Unresolved case:** No data exists for `g3` clicked on **1**; the effect in this scenario is unknown.  

---

### Summary
- **g1 and g2** always flip the clicked cell alone.  
- **g3** flips the cell and its left neighbor when clicked on **0**, but behavior for **1** is unobserved.  
- Rules apply **independently** of remaining clicks or goals.  
- **Unresolved:** No evidence for `g3` on 1; assume further data may refine this rule.
