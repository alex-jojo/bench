---
name: state-prediction-p04-h10
description: |
  State-Transition Skill for Instance P04
---

# State-Transition Skill for Instance P04

## Glyph g1
**Rule:**  
When a **g1** button is clicked:
- If the clicked cell is **0**, it flips itself only.  
- If the clicked cell is **1**, the effect is **not observed** in the provided trajectory.  

**Supporting Evidence:**  
- In **Step 2**, clicking **I** (g1, value 0) flipped only itself (from 0 → 1).  
- No observations exist for g1 clicked on a 1.  

**Application:**  
- Clicking a g1 cell when it is 0 flips only the cell itself.  
- For g1 cells with value 1, the rule is **undetermined** based on the given data.  

---

## Glyph g2
**Rule:**  
When a **g2** button is clicked:
- Regardless of the clicked cell's value (**0** or **1**), it flips **itself** and its **right neighbor** (if the neighbor exists).  

**Supporting Evidence:**  
- **Step 1:** Clicking **H** (g2, value 1) flipped itself (H: 1 → 0) and right neighbor **I** (1 → 0).  
- **Step 4:** Clicking **H** (g2, value 0) flipped itself (H: 0 → 1) and right neighbor **I** (1 → 0).  

**Application:**  
- Clicking a g2 cell always flips itself and its right neighbor (if in bounds).  

---

## Glyph g3
**Rule:**  
When a **g3** button is clicked:
- If the clicked cell is **1**, it flips its **right neighbor** (if exists), otherwise the **left neighbor**.  
- If the clicked cell is **0**, it flips its **left neighbor** (if exists), otherwise the **right neighbor**.  

**Supporting Evidence:**  
- **Step 3:** Clicking **C** (g3, value 1) flipped itself (C: 1 → 0) and **left neighbor B** (0 → 1) (no right neighbor).  
- **Step 5:** Clicking **A** (g3, value 1) flipped itself (A: 1 → 0) and **right neighbor B** (1 → 0) (no left neighbor).  
- **Step 6:** Clicking **E** (g3, value 0) flipped itself (E: 0 → 1) and **left neighbor D** (1 → 0).  

**Application:**  
- For a g3 cell:  
  - If **value is 1**, prioritize flipping the **right neighbor** (if exists), else the **left**.  
  - If **value is 0**, prioritize flipping the **left neighbor** (if exists), else the **right**.  

---

## Unresolved Cases
- **g1** when clicked on a 1: No evidence in the trajectory.  
- **g3** rules depend on the clicked cell's value and position, but the behavior is consistent with the observed transitions.  

**Trajectory IDs:** H10 (all steps).
