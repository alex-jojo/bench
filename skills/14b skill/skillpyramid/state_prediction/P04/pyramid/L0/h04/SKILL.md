---
name: state-prediction-p04-h04
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### **Glyph g1 Rules**
- **Observations**: Clicking g1 cells (positions D, G, I) in the trajectory:
  - **Original value 1** (e.g., D, I): Flips itself and the **right neighbor** if it exists.  
    - Example: Clicking D (1) flipped D (1→0) and E (1→0).  
    - Example: Clicking I (1) flipped I (1→0) (no right neighbor, so only itself).  
  - **Original value 0** (e.g., G): Flips only itself.  
    - Example: Clicking G (0) flipped G (0→1).  
- **Application**: When clicking a g1 cell:  
  - If the cell is **1**, flip it and its **right neighbor** (if within bounds).  
  - If the cell is **0**, flip it **only**.  

#### **Glyph g2 Rules**
- **Observations**: Clicking g2 cells (positions B, F) in the trajectory:
  - **Original value 1** (e.g., B): Flips itself and the **right neighbor** if it exists.  
    - Example: Clicking B (1) flipped B (1→0) and C (0→1).  
  - **Original value 0** (e.g., F): Flips only itself.  
    - Example: Clicking F (0) flipped F (0→1).  
- **Application**: When clicking a g2 cell:  
  - If the cell is **1**, flip it and its **right neighbor** (if within bounds).  
  - If the cell is **0**, flip it **only**.  

#### **Glyph g3 Rules**
- **Observations**: No clicks on g3 cells (positions A, C, E) in the trajectory.  
  - The only change involving a g3 cell (C) was caused by clicking a g2 cell (B), not by clicking a g3 cell.  
  - No data on the effect of clicking a g3 cell.  
- **Application**: **Insufficient data** to determine the rule for g3 in this trajectory.  
  - Further observations (e.g., clicking g3 cells) are required to infer its behavior.  

---

### Summary
- **g1** and **g2** follow a **self-flip + right-neighbor flip (if 1)** or **self-flip only (if 0)** rule.  
- **g3** rules remain **undetermined** based on this trajectory.  
- **Unresolved case**: g3's behavior is unknown due to lack of direct clicks on g3 cells in the provided data.
