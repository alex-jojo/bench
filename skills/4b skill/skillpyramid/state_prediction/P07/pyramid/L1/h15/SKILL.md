---
name: state-prediction-p07-h15
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**  
- **Rule**: Clicking a g1 cell flips the cell itself.  
- **Evidence**: No explicit steps in the trajectory involve g1, but this rule is inferred as a fallback for untested cases.  

**g2**  
- **Rule**: Clicking a g2 cell flips the cell itself.  
- **Evidence**:  
  - Clicking **H** (g2) flips H from 1 → 0.  
  - Clicking **F** (g2) flips F from 0 → 1.  
  - These steps confirm that g2 cells flip themselves.  

**g3**  
- **Rule**: Clicking a g3 cell flips the cell itself and the cell to the left (if it exists).  
- **Evidence**:  
  - Clicking **E** (g3) flips E (1 → 0) and D (0 → 1).  
  - Clicking **D** (g3) flips D (1 → 0) (no left cell to flip).  
  - Clicking **B** (g3) flips B (0 → 1) and A (0 → 1).  

---

#### **Application Procedure**

1. **For g3**:  
   - [reuse skill: base-cell-flip | when: clicking g3 | provides: flip clicked cell]  
   - If the cell has a left neighbor, [reuse skill: base-cell-flip | when: clicking left neighbor | provides: flip left neighbor]  

2. **For g2**:  
   - [reuse skill: base-cell-flip | when: clicking g2 | provides: flip clicked cell]  

3. **For g1**:  
   - [reuse skill: base-cell-flip | when: clicking g1 | provides: flip clicked cell]  

---

#### **Unresolved Cases**  
- **g1**: No steps in the trajectory involve g1, so its rule remains uncertain.  
- **Boundary Cases**: For glyphs at the edge of the board (e.g., D, H), the rule applies only to valid neighbors (e.g., D has no left neighbor, so only itself is flipped).  

---

#### **Supporting Evidence**  
- **g3**: Steps involving E, D, and B confirm the rule of flipping the clicked cell and the left neighbor.  
- **g2**: Steps involving H and F confirm the rule of flipping the clicked cell.  
- **g1**: No evidence, but assumed to follow the same pattern as g2.  

This skill is grounded in the observed transitions and the public feedback semantics, with unresolved cases explicitly noted.
