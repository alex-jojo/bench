---
name: state-prediction-p04-h18
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0).  
  - **Neighbor Effects**:  
    - If the clicked cell is **1**, the **right neighbor** is flipped if it was **1** (i.e., becomes 0).  
    - If the clicked cell is **0**, the **right neighbor** is flipped if it was **1** (i.e., becomes 0).  
  - **Supporting Evidence**:  
    - Clicking **G (g1, 1)** in step 3: G flips to 0, and right neighbor **H (1)** remains 1.  
    - Clicking **A (g1, 1)** in step 4: A flips to 0, and right neighbor **B (0)** remains 0.  
  - **Unresolved Cases**:  
    - No explicit examples of g1 when clicked on 0. Rules may depend on position (e.g., corner vs. edge).

#### **Glyph g2**
- **Rule**: When clicked, the cell **flips**.  
  - **Neighbor Effects**:  
    - If the clicked cell is **0**, the **left neighbor** is flipped if it was **1** (i.e., becomes 0).  
    - If the clicked cell is **1**, the **right neighbor** is flipped if it was **1** (i.e., becomes 0).  
  - **Supporting Evidence**:  
    - Clicking **H (g2, 0)** in step 2: H flips to 1, and left neighbor **G (1)** becomes 0.  
    - Clicking **D (g2, 0)** in step 5: D flips to 1, and left neighbor **C (1)** becomes 1 (no flip).  
  - **Unresolved Cases**:  
    - No explicit examples of g2 when clicked on 1. Rules may vary based on position.

#### **Glyph g3**
- **Rule**: When clicked, the cell **flips**.  
  - **Neighbor Effects**:  
    - If the clicked cell is **0**, the **left neighbor** is flipped if it was **1** (i.e., becomes 0).  
    - If the clicked cell is **1**, the **right neighbor** is flipped if it was **1** (i.e., becomes 0).  
  - **Supporting Evidence**:  
    - Clicking **E (g3, 0)** in step 1: E flips to 1, and left neighbor **D (1)** becomes 0.  
    - Clicking **A (g3, 1)** in step 4: A flips to 0, and right neighbor **B (0)** remains 0.  
  - **Unresolved Cases**:  
    - No explicit examples of g3 when clicked on 1. Rules may depend on position (e.g., corner vs. edge).

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Determine the original state** of the clicked cell and its neighbors.  
3. **Apply the rule** for the glyph:  
   - **Flip the clicked cell** (0→1 or 1→0).  
   - For **g1**, check the **right neighbor** and flip if it was 1 (when clicked cell is 1) or 0 (when clicked cell is 0).  
   - For **g2**, check the **left neighbor** and flip if it was 1 (when clicked cell is 0) or the **right neighbor** if it was 1 (when clicked cell is 1).  
   - For **g3**, check the **left neighbor** and flip if it was 1 (when clicked cell is 0) or the **right neighbor** if it was 1 (when clicked cell is 1).  
4. **Simultaneously apply all changes** using the original board state.  
5. **Repeat** for subsequent clicks.  

**Note**: Rules are inferred from the provided trajectory. Unresolved cases may depend on the clicked cell's position (e.g., corners vs. edges).
