---
name: state-prediction-p05-h20
description: |
  Skill for Instance P05
---

### Skill for Instance P05

#### Glyph g1
**Observations**:  
- In trajectory H20, clicking button **H** (g1, value 1) changed it to 0. No other g1 cells were clicked in this trajectory.  

**Supported Rule**:  
When a **g1 cell is 1** before being clicked, it **flips to 0**.  

**Application**:  
- Clicking a g1 cell with value 1 toggles it to 0.  
- **Uncertainty**: No evidence exists for what happens when a g1 cell is 0. This case remains untested.  

---

#### Glyph g2
**Observations**:  
- In trajectory H20, clicking **G** (g2, value 0) toggled it to 1.  
- Clicking **C** (g2, value 1) toggled it to 0.  
- Clicking **G** (g2, value 1) toggled it to 0.  

**Supported Rule**:  
When a **g2 cell is clicked**, its value **toggles** (0 → 1, 1 → 0).  

**Application**:  
- Clicking any g2 cell always flips its value.  
- **Boundary Handling**: Changes are applied to the original board state, and no neighboring cells are affected.  

---

#### Glyph g3
**Observations**:  
- No g3 cells were clicked in trajectory H20.  

**Supported Rule**:  
**No evidence** is available to infer a transition rule for g3 from this trajectory.  

**Application**:  
- The behavior of g3 cells remains **untested** in this context.  

---

### Summary of Applicability  
- **g1**: Only confirmed for cells with value 1.  
- **g2**: Fully determined; toggles the clicked cell.  
- **g3**: No data; rule unknown.  

**Unresolved Cases**:  
- g1 when value is 0.  
- g3 in all scenarios.  

**Trajectory Cited**: H20.
