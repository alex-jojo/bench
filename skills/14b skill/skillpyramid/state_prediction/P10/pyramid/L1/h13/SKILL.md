---
name: state-prediction-p10-h13
description: |
  Skill: State Transition Rules for Glyphs g1, g2, g3 with Reused Toggle Operation
---

# Skill: State Transition Rules for Glyphs g1, g2, g3

## Glyph g3  
**Observed Behavior**:  
- Clicking a **g3** cell triggers a reusable toggle operation.  
- **No neighbors are affected** regardless of the original value of the clicked cell.  

**Supporting Evidence**:  
- **Trajectory H13**:  
  - Step 1: Clicking **I** (g3, original value 1) → I flips to 0 (no other changes).  
  - Step 3: Clicking **A** (g3, original value 0) → A flips to 1 (no other changes).  

**Application**:  
[reuse skill: toggle-clicked-cell-value | when: cell is clicked to toggle its value | provides: cell's value is flipped]  
No neighboring cells are modified.  

---

## Glyph g2  
**Observed Behavior**:  
- Clicking a **g2** cell triggers a reusable toggle operation for the clicked cell.  
- **Neighbors are affected based on the original value of the clicked cell**:  
  - If the clicked cell was **0**, the **up neighbor** is flipped (0 → 1 or 1 → 0).  
  - If the clicked cell was **1**, the **right neighbor** is flipped (0 → 1 or 1 → 0).  

**Supporting Evidence**:  
- **Trajectory H13**:  
  - Step 2: Clicking **F** (g2, original value 0) → F flips to 1, and **E** (up neighbor, original 0) flips to 1.  
  - Step 4: Clicking **G** (g2, original value 1) → G flips to 0, and **H** (right neighbor, original 0) flips to 1.  

**Application**:  
[reuse skill: toggle-clicked-cell-value | when: cell is clicked to toggle its value | provides: cell's value is flipped]  
1. If the original value was **0**, invert the **up neighbor** (if it exists).  
2. If the original value was **1**, invert the **right neighbor** (if it exists).  

---

## Glyph g1  
**Observations**:  
- No **g1** buttons were clicked in the provided trajectory (H13).  
- **No evidence** is available to determine the transition rules for **g1** from this data.  

**Application**:  
The transition rules for **g1** cannot be inferred from the given trajectory. Additional observations involving **g1** clicks are required to define its behavior.  

---

### Notes on Uncertainty  
- The rules for **g2** are inferred from two data points and assume neighbor directionality (up for 0, right for 1). Other possibilities (e.g., different directions or conditions) remain untested.  
- **g1** rules are entirely unknown based on this trajectory.
