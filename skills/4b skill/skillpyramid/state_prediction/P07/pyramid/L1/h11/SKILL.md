---
name: state-prediction-p07-h11
description: |
  Skill Output
---

### Skill Output

**Rules for Glyphs g1, g2, and g3:**

**g1:**  
- When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **No neighbors are affected**.  

**g2:**  
- When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **No neighbors are affected**.  

**g3:**  
- When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- If the original value of the clicked cell is **0**, the **left neighbor** (cell to the immediate left) also **flips**.  

---

**Application Procedure:**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original value** of the clicked cell before the click.  
3. **Apply the rule**:  
   - For **g1** or **g2**:  
     [reuse skill: base-cell-flip | when: g1 or g2 | provides: flip clicked cell]  
   - For **g3**:  
     [reuse skill: base-cell-flip | when: g3 | provides: flip clicked cell]  
     If the clicked cell is **0**, [reuse skill: base-cell-flip | when: g3 | provides: flip left neighbor]  
4. **Apply all changes simultaneously** using the original board state.  

---

**Supported Rules:**  
- **g1** and **g2** always flip the clicked cell, with no neighbor effects.  
- **g3** flips the clicked cell, and if it was **0**, it also flips the left neighbor.  

**Unresolved Cases:**  
- The rule for **g3** when the clicked cell is **0** is based on the observed step where **B** (g3, 0) flipped **B** and **A**. This rule may not apply to other positions if the left neighbor is out of bounds (e.g., **D** has no left neighbor).  
- The rule for **g3** is inferred from limited data and may not generalize to all positions. Further observations would be needed to confirm consistency.  

**Terminal Reward:**  
- The terminal reward of **1** is achieved by the final click on **B** (g3, 0), which flipped **B** to **1** and **A** to **1**, aligning with the goal state **110100110**.
