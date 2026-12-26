---
name: state-prediction-p01-h06
description: |
  Skill for Instance P01
---

### Skill for Instance P01

#### Glyph g1
**Evidence:**  
- Clicking H (g1, value 0) flipped it to 1 (Step 2).  
- Clicking A (g1, value 1) flipped it to 0 (Step 4).  
- Clicking I (g1, value 0) flipped it to 1 (Step 7).  

**Rule:**  
When a **g1** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected.  

**Application:**  
For any **g1** button, clicking it toggles its state. For example, if a **g1** cell is 1, it becomes 0 after a click.  

---

#### Glyph g2
**Evidence:**  
- Clicking G (g2, value 1) flipped it to 0 (Step 3).  
- Clicking E (g2, value 1) would flip it to 0 (untested in this trajectory).  

**Rule:**  
When a **g2** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected.  

**Application:**  
For any **g2** button, clicking it toggles its state. For example, if a **g2** cell is 0, it becomes 1 after a click.  

---

#### Glyph g3
**Evidence:**  
- Clicking D (g3, value 1) flipped it to 0 (Step 1).  
- Clicking B (g3, value 0) flipped it to 1 (Step 5).  

**Rule:**  
When a **g3** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected.  

**Application:**  
For any **g3** button, clicking it toggles its state. For example, if a **g3** cell is 1, it becomes 0 after a click.  

---

### Notes on Uncertainty  
- The rules **do not involve neighbors** based on the provided trajectory. All observed changes only affect the clicked cell.  
- The problem statement allows for neighbor effects, but **no evidence of such behavior** is present in the given data.  
- The rules apply **independently of the goal** and remaining clicks.  

**Example Prediction:**  
If a new board has a **g2** cell at position E (value 1) and it is clicked, the board will update to have E = 0, with all other cells unchanged.
