---
name: state-prediction-p04-h11
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### **g1**
- **When clicked and the cell is 0**: Flip to 1. **No neighbors are affected**.
- **When clicked and the cell is 1**: Flip to 0. **No neighbors are affected**.

### **g2**
- **When clicked and the cell is 0**: 
  - Flip the cell to 1. 
  - Flip the **right neighbor** to 0.
- **When clicked and the cell is 1**: 
  - Flip the cell to 0. 
  - Flip the **left neighbor** to 1.

### **g3**
- **When clicked and the cell is 0**: 
  - Flip the cell to 1. 
  - Flip the **left neighbor** to 0. 
  - Flip the **cell two rows down** to 1.
- **When clicked and the cell is 1**: 
  - Flip the cell to 0. 
  - Flip the **left neighbor** to 0. 
  - Flip the **right neighbor** to 0.

---

## Application Procedure

### **g1**
- Clicking a cell with value 0: 
  - Flip the cell to 1. 
  - **No other cells are modified**.
- Clicking a cell with value 1: 
  - Flip the cell to 0. 
  - **No other cells are modified**.

### **g2**
- Clicking a cell with value 0: 
  - Flip the cell to 1. 
  - Flip the **right neighbor** to 0.
- Clicking a cell with value 1: 
  - Flip the cell to 0. 
  - Flip the **left neighbor** to 1.

### **g3**
- Clicking a cell with value 0: 
  - Flip the cell to 1. 
  - Flip the **left neighbor** to 0. 
  - Flip the **cell two rows down** to 1.
- Clicking a cell with value 1: 
  - Flip the cell to 0. 
  - Flip the **left neighbor** to 0. 
  - Flip the **right neighbor** to 0.

---

## Unresolved Cases

- **g3** behavior at board boundaries (e.g., clicking a cell in the top row with no row above) is not fully tested. For example, clicking a cell in the top row with value 0 may not affect the cell two rows down if it is out of bounds.
- **g2** rules for cells at the rightmost column (e.g., clicking I, which has no right neighbor) are not explicitly tested. The rule assumes the right neighbor exists, but this may not always be the case.

---

## Evidence from Trajectories

- **g1**: Confirmed by the final click on I (value 0 → 1) with no neighbor changes.
- **g2**: Confirmed by the fourth click on H (value 0 → 1, right neighbor I → 0).
- **g3**: Confirmed by the first, second, and third clicks, with consistent effects on left, right, and two-row-down neighbors.
```
