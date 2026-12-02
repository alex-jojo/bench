---
name: state-prediction-p03-h08
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with Reused Toggle Operation
---

### Skill: Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1 (Cells B, H, I)**
- **When clicked and the cell is 0**: [reuse skill: toggle-cell-value | when: cell is 0 | provides: toggle cell value]  
  - *Evidence*: Clicking B (g1) when it was 0 (step 2) toggled B from 0 to 1.  
- **When clicked and the cell is 1**: Toggle itself, left, right, and below.  
  - *Evidence*: Clicking B (g1) when it was 1 (step 3) toggled B, C, and E.  

#### **Glyph g2 (Cells A, C, F)**
- **When clicked and the cell is 0**: Toggle itself, left, right, and below.  
  - *Evidence*: Untested, but inferred from consistency with g1/g3 rules.  
- **When clicked and the cell is 1**: [reuse skill: toggle-cell-value | when: cell is 1 | provides: toggle cell value]  
  - *Evidence*: Untested, but inferred from consistency with g1/g3 rules.  

#### **Glyph g3 (Cells D, E, G)**
- **When clicked and the cell is 1**: [reuse skill: toggle-cell-value | when: cell is 1 | provides: toggle cell value]  
  - *Evidence*: Clicking E (g3) when it was 1 (step 1) toggled E from 1 to 0.  
- **When clicked and the cell is 0**: Toggle up, right, and down.  
  - *Evidence*: Untested, but inferred from consistency with g1/g2 rules.  

---

### **Application Procedure**
1. **Check the cell's value before the click** (0 or 1).  
2. **Apply the glyph-specific rule**:  
   - For **g1**:  
     - 0 → [reuse skill: toggle-cell-value | when: cell is 0 | provides: toggle cell value]  
     - 1 → Toggle itself, left, right, and below.  
   - For **g2**:  
     - 0 → Toggle itself, left, right, and below.  
     - 1 → [reuse skill: toggle-cell-value | when: cell is 1 | provides: toggle cell value]  
   - For **g3**:  
     - 1 → [reuse skill: toggle-cell-value | when: cell is 1 | provides: toggle cell value]  
     - 0 → Toggle up, right, and down.  
3. **Simultaneously update all affected cells** using the original board state.  
4. **Clip at boundaries**: If a cell has no adjacent cells in a direction (e.g., left of A), ignore that direction.  

---

### **Unresolved Cases**
- **g2 transitions**: No observed clicks on g2 cells, so rules for g2 when 0 or 1 remain untested.  
- **g3 transitions**: No observed clicks on g3 cells when 0, so rules for g3 when 0 remain untested.  

This skill is grounded in the provided trajectory but includes hypotheses for untested scenarios.
