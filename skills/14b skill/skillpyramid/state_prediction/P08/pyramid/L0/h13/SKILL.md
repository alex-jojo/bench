---
name: state-prediction-p08-h13
description: |
  Skill for Instance P08
---

# Skill for Instance P08

## Glyph g1
**Evidence:**  
- Clicking **E** (g1, 0) → flipped to 1.  
- Clicking **I** (g1, 1) → flipped to 0.  
- Clicking **B** (g1, 0) → flipped to 1.  
- Clicking **E** (g1, 1) → flipped to 0.  

**Rule:**  
Clicking a **g1** cell **flips its own state** (0→1 or 1→0), **regardless of its original value**. No neighboring cells are affected.  

**Application:**  
When a **g1** cell is clicked, invert its value. No other cells change.

---

## Glyph g2
**Evidence:**  
- Clicking **C** (g2, 0) → flipped to 1.  
- Clicking **G** (g2, 1) → flipped to 0.  
- Clicking **G** (g2, 0) → flipped to 1.  
- Clicking **C** (g2, 1) → flipped to 0.  

**Rule:**  
Clicking a **g2** cell **flips its own state** (0→1 or 1→0), **regardless of its original value**. No neighboring cells are affected.  

**Application:**  
When a **g2** cell is clicked, invert its value. No other cells change.

---

## Glyph g3
**Evidence:**  
- No clicks on **g3** cells (**A, F, H**) in the trajectory.  

**Rule:**  
**Undetermined.** The trajectory contains no observations of **g3** being clicked. No conclusions can be drawn about its behavior.  

**Application:**  
Insufficient data to define a rule for **g3**. Further observations are required.  

---

### Summary
- **g1** and **g2** flip their own state on click.  
- **g3** rule is **unknown** due to lack of observed clicks.  
- All changes are applied **simultaneously** using the **original board state**.  
- **No neighbor effects** are observed in the provided data.
