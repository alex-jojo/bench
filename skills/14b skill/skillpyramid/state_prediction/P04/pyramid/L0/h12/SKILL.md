---
name: state-prediction-p04-h12
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### **Glyph g1**
**Rule:** Clicking a `g1` cell toggles its own value (0 ↔ 1). No neighboring cells are affected.  
**Evidence:**  
- **Step 1:** Clicked `I` (g1, value 1) → flipped to 0. No other cells changed.  
- **Step 2:** Clicked `G` (g1, value 0) → flipped to 1. No other cells changed.  
- **Step 3:** Clicked `I` (g1, value 0) → flipped to 1. No other cells changed.  
- **Step 6:** Clicked `I` (g1, value 1) → flipped to 0. No other cells changed.  
**Application:** When a `g1` cell is clicked, flip only the clicked cell.  

---

#### **Glyph g2**
**Rule:** When a `g2` cell is **0**, clicking it toggles itself and its **right neighbor**. When a `g2` cell is **1**, the effect is **unobserved** (no data).  
**Evidence:**  
- **Step 5:** Clicked `H` (g2, value 0) → flipped to 1, and right neighbor `I` (value 1) flipped to 0.  
**Application:** If a `g2` cell is 0, toggle itself and its right neighbor. If it is 1, the effect is unknown (requires further observation).  

---

#### **Glyph g3**
**Rule:** When a `g3` cell is **1**, clicking it toggles itself and its **left neighbor**. When a `g3` cell is **0**, the effect is **unobserved** (no data).  
**Evidence:**  
- **Step 4:** Clicked `C` (g3, value 1) → flipped to 0, and left neighbor `B` (value 0) flipped to 1.  
**Application:** If a `g3` cell is 1, toggle itself and its left neighbor. If it is 0, the effect is unknown (requires further observation).  

---

### Notes on Unresolved Cases  
- **g2 and g3** have incomplete rules: their behavior when clicked on **1** (for g2) or **0** (for g3) is not observed in this trajectory.  
- Rules apply **independently** of the goal or remaining clicks.  
- All changes are applied **simultaneously** using the **original board state**.
