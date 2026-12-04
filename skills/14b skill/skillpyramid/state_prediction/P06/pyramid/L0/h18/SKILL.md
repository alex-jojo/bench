---
name: state-prediction-p06-h18
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### Glyph g1 (Buttons A, C, I)
**Rule**: Clicking a g1 button toggles the cell itself and its **right neighbor** (if it exists). This applies **regardless of the cell's value (0 or 1)** before the click.  
**Evidence**:  
- **Step 1**: Clicking G (g1, 0) toggled G (0→1) and H (0→1).  
- **Step 2**: Clicking I (g1, 1) toggled I (1→0). (No right neighbor for I, so only itself toggled.)  
- **Step 4**: Clicking I (g1, 0) toggled I (0→1).  
- **Step 7**: Clicking G (g1, 1) toggled G (1→0) and H (1→0).  

**Application**:  
- For a g1 button at column *c*, clicking it will toggle itself and the cell at column *c+1* (if *c+1 ≤ 3*).  

---

#### Glyph g2 (Buttons C, H)
**Rule**: Clicking a g2 button toggles the cell itself and its **left neighbor** (if it exists). This applies **regardless of the cell's value (0 or 1)** before the click.  
**Evidence**:  
- **Step 6**: Clicking C (g2, 1) toggled C (1→0) and B (0→1).  
- **Step 8**: Clicking H (g2, 0) toggled H (0→1) and G (0→1).  

**Application**:  
- For a g2 button at column *c*, clicking it will toggle itself and the cell at column *c-1* (if *c-1 ≥ 1*).  

---

#### Glyph g3 (Buttons B, D, F)
**Rule**: **Uncertain**. Based on limited evidence:  
- Clicking a g3 button toggles **itself** if it is **1** before the click; **no change** if it is **0**.  
**Evidence**:  
- **Step 3**: Clicking B (g3, 1) toggled B (1→0).  
- **Step 5**: Clicking D (g3, 0) had **no effect**.  

**Unresolved Cases**:  
- No other g3 clicks were observed. The rule might depend on other factors (e.g., neighboring cells, board boundaries), but insufficient data to confirm.  
- **Untested possibility**: The rule might involve toggling neighboring cells (e.g., below or diagonally), but this is not supported by current observations.  

**Application**:  
- Click a g3 button. If it is **1**, toggle it. If it is **0**, do nothing. (This is a provisional hypothesis based on limited evidence.)  

---

### Summary
- **g1** and **g2** have clear, consistent rules based on observed transitions.  
- **g3** requires further testing to confirm its behavior.  
- All rules apply **simultaneously** using the original board state, **without chaining**.  
- **Goal independence**: Rules apply regardless of the target goal or remaining clicks.  

**Trajectory ID**: H18  
**Citations**: Steps 1, 2, 3, 4, 6, 7, 8.
