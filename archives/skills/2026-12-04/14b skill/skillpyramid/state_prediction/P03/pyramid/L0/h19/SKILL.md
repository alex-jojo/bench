---
name: state-prediction-p03-h19
description: |
  Skill for Instance P03
---

### Skill for Instance P03

This skill infers the state-transition rules for glyphs **g1**, **g2**, and **g3** based on the trajectory **H19**. The rules are derived from observed changes in the board after clicks, with uncertainty where evidence is insufficient.

---

#### **g1 (Glyph: g1)**  
**Rule**:  
Clicking a **g1** cell toggles its value **and the cell to the right** (if within bounds) **only if the clicked cell was 1 before the click**.  

**Evidence**:  
- In **H19**, clicking **H** (g1, value 1) toggled **H** (1 → 0) and **I** (0 → 1).  
- No other **g1** clicks were observed, but the rule applies to the right neighbor **only when the clicked cell is 1**.  

**Application**:  
- Click a **g1** cell with value **1**. Toggle itself and the cell to the right (if it exists).  
- If the cell is **0**, no change occurs.  

---

#### **g2 (Glyph: g2)**  
**Rule**:  
Clicking a **g2** cell **toggles its value** (0 → 1 or 1 → 0) **regardless of its current state**.  

**Evidence**:  
- In **H19**, clicking **A** (g2, value 0) toggled it to **1**.  
- No other **g2** clicks were observed, but the rule implies a **universal toggle** (0 ↔ 1).  

**Application**:  
- Click any **g2** cell to toggle its value.  
- No conditions on the cell’s prior state.  

---

#### **g3 (Glyph: g3)**  
**Rule**:  
Clicking a **g3** cell **toggles it from 1 to 0** if it was **1 before the click**. If it was **0**, **no change** occurs.  

**Evidence**:  
- In **H19**, clicking **E** (g3, value 1) toggled it to **0**.  
- Clicking **D** (g3, value 1) toggled it to **0**.  
- No **g3** cells with value **0** were clicked, so behavior for 0 is untested.  

**Application**:  
- Click a **g3** cell. If it was **1**, toggle it to **0**.  
- If it was **0**, no change.  

---

### Unresolved Cases  
- **g2**: No evidence for toggling a **g2** cell from **1 → 0**. The rule assumes universality but requires further testing.  
- **g3**: Behavior for **0** is unobserved; may toggle or remain unchanged.  

### Summary  
Use the above rules to predict board changes for new clicks. Apply rules **simultaneously** using the **original board state** before any clicks. Do not trigger chained clicks.
