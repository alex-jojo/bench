---
name: state-prediction-p08-h13
description: |
  Provisional Skill for Instance P08
---

# Provisional Skill for Instance P08

## Glyph g1
**Evidence**:  
- Clicking **E** (g1, value 0) toggles it to 1.  
- Clicking **E** (g1, value 1) toggles it to 0.  
- Clicking **B** (g1, value 0) toggles it to 1.  
- Clicking **I** (g1, value 1) toggles it to 0.  

**Rule**:  
Clicking a **g1** cell toggles its value (0 → 1 or 1 → 0). No neighboring cells are affected in the observed steps.  

**Application**:  
[reuse skill: toggle-cell-value | when: clicking g1 cell | provides: toggle cell value]

---

## Glyph g2  
**Evidence**:  
- Clicking **C** (g2, value 0) toggles it to 1.  
- Clicking **G** (g2, value 1) toggles it to 0.  
- Clicking **G** (g2, value 0) toggles it to 1.  
- Clicking **C** (g2, value 1) toggles it to 0.  

**Rule**:  
Clicking a **g2** cell toggles its value (0 → 1 or 1 → 0). No neighboring cells are affected in the observed steps.  

**Application**:  
[reuse skill: toggle-cell-value | when: clicking g2 cell | provides: toggle cell value]

---

## Glyph g3  
**Evidence**:  
- No clicks on **g3** buttons (A, F, H) are recorded in the trajectory.  

**Rule**:  
**Unresolved**. The observed trajectory provides no data about **g3** behavior. Possible rules (e.g., toggling, affecting neighbors) remain untested.  

**Application**:  
Cannot be determined from this trajectory. Further observations are required.  

---

## Notes  
- The observed transitions for **g1** and **g2** are consistent with the **toggle-cell-value** operation.  
- **g3** rules are **untested** due to no clicks in the provided trajectory.  
- The evidence does not rule out neighbor effects for any glyph, but no such effects were observed.  
- Rules apply to the original board state and do not trigger chained clicks.
