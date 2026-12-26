---
name: state-prediction-p04-h05
description: |
  State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## g1
### Supporting Evidence
- **Trajectory H05, Step 4**: Clicking **D (g1)** on a **0** flipped **D** from **0 → 1**. No other cells changed.  
  - Original state: `101010111`  
  - After clicking D: `101110111`  
  - Only D changed (from 0 to 1).  

### Rule
- When **g1** is clicked:  
  - **Always flip the clicked cell** (regardless of its original value).  
  - **No effect on neighbors** (based on observed behavior).  

### Application
- Clicking any **g1** cell toggles its value (0 ↔ 1).  
- **Uncertainty**: Only one observed case; behavior for g1 clicked on **1** is untested.

---

## g2
### Supporting Evidence
- **Trajectory H05, Steps 1, 2, 3, 5**: Clicking **F (g2)** on **0** or **1** toggled **F** alone.  
  - Example:  
    - Step 1: `110010111` → `110011111` (F: 0 → 1).  
    - Step 2: `110011111` → `101011111` (F: 1 → 0).  
    - No other cells changed in these steps.  

### Rule
- When **g2** is clicked:  
  - **Always flip the clicked cell** (regardless of its original value).  
  - **No effect on neighbors** (based on observed behavior).  

### Application
- Clicking any **g2** cell toggles its value (0 ↔ 1).  
- **Uncertainty**: No neighbor effects observed; behavior for g2 clicked on **1** (if any) is consistent with flipping itself.

---

## g3
### Supporting Evidence
- **Trajectory H05, Step 6**: Clicking **C (g3)** on **1** flipped **C** from **1 → 0** and **B** (left neighbor) from **0 → 1**.  
  - Original state: `101111111`  
  - After clicking C: `110111111`  
  - **C** (clicked cell): 1 → 0  
  - **B** (left neighbor): 0 → 1  

### Rule
- When **g3** is clicked:  
  - If the clicked cell was **1**, flip **itself** and its **left neighbor**.  
  - If the clicked cell was **0**, the rule is **untested** (no observed evidence).  

### Application
- Clicking a **g3** cell:  
  - If it was **1**, flip it and its **left neighbor**.  
  - If it was **0**, the effect is **unknown** (no evidence).  

### Uncertainty
- Only one observed case for g3. Behavior for g3 clicked on **0** is untested.  

---

## Summary of Rules
- **g1**: Flip clicked cell (no neighbors).  
- **g2**: Flip clicked cell (no neighbors).  
- **g3**: If clicked on **1**, flip itself and left neighbor; if clicked on **0**, effect unknown.  

**Note**: Rules apply simultaneously using the original board state. Neighbors are clipped at boundaries.
