---
name: state-prediction-p06-h18
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**g1**  
- **When clicked on a 0**:  
  - Flips the clicked cell to **1**.  
  - Flips the **right neighbor** to **1** if it is **0**.  
- **When clicked on a 1**:  
  - Flips the clicked cell to **0**.  
  - **No changes** to neighbors.  

**g2**  
- **When clicked on a 1**:  
  - Flips the clicked cell to **0**.  
  - Flips the **left neighbor** to **1** if it is **0**.  
- **When clicked on a 0**:  
  - **Unverified**. No data in the trajectory confirms this case.  

**g3**  
- **When clicked on any value**:  
  - Flips the clicked cell to the **opposite value** (0 → 1, 1 → 0).  
  - **No changes** to neighbors.  

---

#### **Supporting Evidence**

- **g1**:  
  - **Click G (0)**: Flipped to 1, and right neighbor H (0) flipped to 1.  
  - **Click I (1)**: Flipped to 0.  
  - **Click G (0)** again: Flipped to 1 (no right neighbor).  
- **g3**:  
  - **Click B (1)**: Flipped to 0.  
  - **Click D (1)**: Flipped to 0.  
  - **Click F (0)**: Not observed, but inferred from the rule.  
- **g2**:  
  - **Click C (1)**: Flipped to 0, and left neighbor B (0) flipped to 1.  

---

#### **Application Procedure**

1. **Identify the glyph** of the clicked button.  
2. **Check the original state** of the clicked cell and its neighbors.  
3. **Apply the rule** based on the glyph and the clicked cell's value:  
   - **g1**:  
     - If clicked cell is **0**: Flip to 1 and right neighbor (if 0) to 1.  
     - If clicked cell is **1**: Flip to 0.  
   - **g2**:  
     - If clicked cell is **1**: Flip to 0 and left neighbor (if 0) to 1.  
     - If clicked cell is **0**: Rule **unverified**; no evidence.  
   - **g3**:  
     - Flip clicked cell to the opposite value (0 → 1, 1 → 0).  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** and ignore non-adjacent neighbors.  

---

#### **Unresolved Cases**

- **g2** behavior when clicked on a **0** is **unverified** due to lack of observed data.  
- **g1** rule for right neighbor flipping is **conditional** (only when neighbor is 0).  
- **g3** rule is **universal** (flips regardless of value).  

This skill is grounded in the observed trajectory and applies to all boards and goals.
