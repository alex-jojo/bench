---
name: state-prediction-p09-h18
description: |
  Skill for Instance P09
---

### Skill for Instance P09

#### Glyph g1
**Evidence:**  
- Clicking D (g1, value 0) flipped D from 0 to 1 (step 3 of trajectory H18).  
- No other changes occurred in this step.  

**Rule:**  
Clicking a **g1** cell flips the **clicked cell itself** regardless of its original value (0 or 1). No neighbors are affected.  

**Application:**  
When a g1 cell is clicked, its value is toggled (0→1 or 1→0). Neighboring cells remain unchanged.  

---

#### Glyph g2
**Evidence:**  
- Clicking C (g2, value 0) flipped C from 0 to 1 (step 2 of trajectory H18).  
- Clicking A (g2, value 1) flipped A from 1 to 0 (step 4 of trajectory H18).  
- Clicking F (g2, value 0) flipped F from 0 to 1 (step 7 of trajectory H18).  

**Rule:**  
Clicking a **g2** cell flips the **clicked cell itself** regardless of its original value (0 or 1). No neighbors are affected.  

**Application:**  
When a g2 cell is clicked, its value is toggled (0→1 or 1→0). Neighboring cells remain unchanged.  

---

#### Glyph g3
**Evidence:**  
- Clicking H (g3, value 1) flipped H from 1 to 0 (step 1 of trajectory H18).  
- Clicking H (g3, value 0) flipped H from 0 to 1 (step 5 of trajectory H18).  
- Clicking G (g3, value 0) flipped G from 0 to 1 (step 6 of trajectory H18).  

**Rule:**  
Clicking a **g3** cell flips the **clicked cell itself** regardless of its original value (0 or 1). No neighbors are affected.  

**Application:**  
When a g3 cell is clicked, its value is toggled (0→1 or 1→0). Neighboring cells remain unchanged.  

---

### Notes on Uncertainty  
- **No evidence of neighbor effects:** All observed transitions in the trajectory only involved the clicked cell. The rules for neighbors (e.g., "down_right" or "self") are not supported by the data.  
- **Unresolved cases:** The rules for glyphs g1, g2, and g3 are inferred solely based on self-flipping behavior. Neighbor interactions (if any) remain untested in this trajectory.  

This skill applies to any 3x3 board with these glyphs, assuming the same transition rules.
