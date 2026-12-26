---
name: state-prediction-p03-h19
description: |
  Skill for Instance P03
---

### Skill for Instance P03

#### Glyph g1
**Evidence:**  
In trajectory H19, clicking **H** (glyph g1) changed its value from **1 → 0**. No other cells changed.  
- **Rule:** Clicking a **g1** button toggles its own value (0 ↔ 1).  
- **Application:** When a g1 button is clicked, flip its current value. No neighbors are affected.  

#### Glyph g2
**Evidence:**  
In trajectory H19, clicking **A** (glyph g2) changed its value from **0 → 1**. No other cells changed.  
- **Rule:** Clicking a **g2** button toggles its own value (0 ↔ 1).  
- **Application:** When a g2 button is clicked, flip its current value. No neighbors are affected.  

#### Glyph g3
**Evidence:**  
In trajectory H19, clicking **E** (glyph g3) changed its value from **1 → 0**, and clicking **D** (glyph g3) changed its value from **1 → 0**. No other cells changed.  
- **Rule:** Clicking a **g3** button toggles its own value (0 ↔ 1).  
- **Application:** When a g3 button is clicked, flip its current value. No neighbors are affected.  

#### Unresolved Cases
- **Neighbor effects:** The rules for g1, g2, and g3 only involve the clicked cell. No evidence of neighbor interactions in the provided trajectory.  
- **0-click behavior:** No examples of clicking a 0-valued cell for any glyph in the trajectory. The rules for 0-clicks remain untested.  

#### Application Procedure
To predict the board after a click:  
1. Identify the clicked cell's glyph and its current value (0 or 1).  
2. Toggle the clicked cell's value (0 ↔ 1).  
3. Leave all other cells unchanged.  

This skill applies to all boards with glyphs g1, g2, and g3, based on observed transitions in trajectory H19.
