---
name: state-prediction-p03-h09
description: |
  Skill: Transition Rules for Glyphs in Instance P03
---

### Skill: Transition Rules for Glyphs in Instance P03

#### **Glyph g1**  
**Evidence**:  
- In trajectory H09, clicking **H** (glyph g1, value 1) toggled **H** (from 1→0) and the cell to its right (**I**, from 0→1).  
- This suggests that **when a g1 cell is 1 before the click, it toggles itself and the cell to the right**.  

**Application**:  
- Click a g1 cell. If its value is **1**, toggle itself and the cell to the right (clip at board boundaries).  
- **Unresolved**: No evidence for g1 when the clicked cell is 0.  

---

#### **Glyph g2**  
**Evidence**:  
- In trajectory H09, clicking **C** (glyph g2, value 0) toggled **C** (from 0→1).  
- This suggests that **when a g2 cell is 0 before the click, it toggles itself**.  

**Application**:  
- Click a g2 cell. If its value is **0**, toggle itself.  
- **Unresolved**: No evidence for g2 when the clicked cell is 1.  

---

#### **Glyph g3**  
**Evidence**:  
- In trajectory H09:  
  - Clicking **D** (glyph g3, value 1) toggled **D** (1→0).  
  - Clicking **G** (glyph g3, value 1) toggled **G** (1→0).  
  - Clicking **D** (glyph g3, value 0) toggled **D** (0→1).  
- This suggests that **g3 cells toggle themselves regardless of their pre-click value (0 or 1)**.  

**Application**:  
- Click a g3 cell. Toggle itself (no effect on neighbors).  
- **Unresolved**: No evidence for neighbor interactions or boundary clipping.  

---

### **Notes**  
- Rules apply **independently of the goal** and remaining clicks.  
- **Untested possibilities**:  
  - g1 when the cell is 0.  
  - g2 when the cell is 1.  
  - g3 interactions with neighbors or boundary clipping.  
- **Confirmed behavior**:  
  - g1 toggles self and right neighbor (if exists) when value is 1.  
  - g2 toggles self when value is 0.  
  - g3 toggles self regardless of value.
