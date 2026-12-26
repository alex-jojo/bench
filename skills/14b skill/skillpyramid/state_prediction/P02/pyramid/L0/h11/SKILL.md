---
name: state-prediction-p02-h11
description: |
  Skill for Instance P02
---

### Skill for Instance P02

#### **Glyph g1**
- **Observed Behavior**: 
  - When clicked with original value **1**, the clicked cell flips, and the **diagonally down-right neighbor** (if in bounds) also flips. 
  - Example: Clicking A (1,1) with value 1 flipped A and E (2,2). Clicking F (2,3) with value 1 flipped F and I (3,3). 
  - **Uncertainty**: The rule for g1 when clicked with original value 0 is untested. The behavior for out-of-bounds neighbors (e.g., clicking F (2,3) where down-right is out of bounds) may involve flipping the **directly below** neighbor instead of the diagonally down-right.

- **Application**: 
  - Clicking a g1 cell with value **1** flips the cell and its diagonally down-right neighbor (if in bounds). If the neighbor is out of bounds, flip the **directly below** neighbor (if in bounds). 
  - **Unresolved**: No evidence for g1 clicked with value 0.

---

#### **Glyph g2**
- **Observed Behavior**: 
  - When clicked with original value **0**, the **right neighbor** flips. 
  - Example: Clicking D (2,1) with value 0 flipped E (2,2). 
  - **Uncertainty**: No evidence for g2 clicked with original value 1.

- **Application**: 
  - Clicking a g2 cell with value **0** flips the **right neighbor** (if in bounds). 
  - **Unresolved**: Rule for g2 when clicked with value 1 is unknown.

---

#### **Glyph g3**
- **Observed Behavior**: 
  - When clicked with original value **0**, the **clicked cell** flips. 
  - When clicked with original value **1**, the **clicked cell** and its **right neighbor** (if in bounds) flip. 
  - Examples: 
    - Clicking B (1,2) with value 0 flipped only B. 
    - Clicking B (1,2) with value 1 flipped B and C (1,3).

- **Application**: 
  - Clicking a g3 cell: 
    - If original value is **0**, flip the **clicked cell**. 
    - If original value is **1**, flip the **clicked cell** and its **right neighbor** (if in bounds). 

---

### Summary of Rules
- **g1**: Flips clicked cell and diagonally down-right neighbor (or directly below if out of bounds) when clicked with value 1. No data for value 0.  
- **g2**: Flips right neighbor when clicked with value 0. No data for value 1.  
- **g3**: Flips clicked cell (value 0) or clicked cell and right neighbor (value 1).  

**Note**: These rules are inferred from the trajectory H11. Unresolved cases (e.g., g1 with value 0, g2 with value 1) require further testing.
