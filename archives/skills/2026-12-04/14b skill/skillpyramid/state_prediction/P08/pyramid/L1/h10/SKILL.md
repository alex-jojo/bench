---
name: state-prediction-p08-h10
description: |
  Skill for Instance P08 with toggle operation reuse
---

# Skill for Instance P08

## Glyph g1 (Buttons B, E, H)
**Observed Evidence**:  
- Clicking **E (g1)** when it was **0** toggled **E** and **H** (from 0→1 and 0→1).  
- Clicking **B (g1)** when it was **0** toggled **B** (0→1) but **E** remained unchanged (1→1).  

**Inferred Rule**:  
When a **g1** cell is clicked and it is **0**, it toggles **itself** (via [reuse skill: toggle-cell-value | when: cell clicked | provides: self-toggle]) and the **cell directly below** (if that cell exists and is within bounds). However, the observed inconsistency (E remained unchanged in the second step) suggests that the rule might depend on the **state of the cell below** (e.g., only toggles if the cell below is 0). This remains **unconfirmed** due to limited data.  

**Application**:  
- Click a **g1** cell when it is **0**.  
- [reuse skill: toggle-cell-value | when: cell clicked | provides: self-toggle]  
- Toggle the **cell directly below** (e.g., clicking **B** toggles **B** and **E**; clicking **E** toggles **E** and **H**).  
- **Unresolved**: Whether the cell below must be 0 for the toggle to occur.  

---

## Glyph g2 (Buttons D, G, C)
**Observed Evidence**:  
- Clicking **G (g2)** when it was **1** toggled **G** (1→0).  

**Inferred Rule**:  
When a **g2** cell is clicked, it toggles **itself** (via [reuse skill: toggle-cell-value | when: cell clicked | provides: self-toggle]).  

**Application**:  
- Click any **g2** cell.  
- [reuse skill: toggle-cell-value | when: cell clicked | provides: self-toggle]  
- **No evidence** for interactions with neighboring cells.  

---

## Glyph g3 (Buttons C, F, H)
**Observed Evidence**:  
- Clicking **F (g3)** when it was **0** toggled **F** (0→1).  

**Inferred Rule**:  
When a **g3** cell is clicked, it toggles **itself** (via [reuse skill: toggle-cell-value | when: cell clicked | provides: self-toggle]).  

**Application**:  
- Click any **g3** cell.  
- [reuse skill: toggle-cell-value | when: cell clicked | provides: self-toggle]  
- **No evidence** for interactions with neighboring cells.  

---

## Summary of Uncertainties  
- **g1**: The rule for toggling the cell below is **unconfirmed** due to conflicting observations (e.g., step 2 vs. step 1).  
- **g2** and **g3**: No evidence of interactions with neighboring cells; only self-toggle (via [reuse skill: toggle-cell-value | when: cell clicked | provides: self-toggle]) is observed.  
- **All rules** apply **simultaneously** using the **original board state** and **clip at boundaries**.  

**Trajectory Cited**: H10 (steps 1–4).
