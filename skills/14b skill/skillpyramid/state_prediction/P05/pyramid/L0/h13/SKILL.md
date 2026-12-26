---
name: state-prediction-p05-h13
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (buttons B, F, H)**
- **Evidence**: 
  - Clicking **B (g1)** when it was **1** flipped **H** (row 3, column 2) from **0 → 1** (step 5).
  - Clicking **H (g1)** when it was **1** flipped **G** (row 3, column 1) from **0 → 1** (step 6).
- **Inferred Rule**: 
  - When **g1 is clicked on 1**, it flips the **cell to the left** (if in column 2 or 3) or the **cell below** (if in column 2). This inconsistency suggests the rule might depend on the clicked cell's position, but further data is needed to clarify.
- **Application**: 
  - If a **g1** button is clicked and its original value is **1**, flip the **cell to the left** (if valid) or the **cell below** (if valid), depending on the position. If uncertain, assume the **cell to the left** for column 2 and **cell below** for column 3.

#### **Glyph g2 (buttons A, C, G)**
- **Evidence**: 
  - Clicking **G (g2)** when it was **0** flipped **G** (step 1) but later flipped **A** (step 3) when it was **0**.
  - Clicking **G (g2)** when it was **1** flipped **A** (step 7).
- **Inferred Rule**: 
  - When **g2 is clicked on 0**, it flips the **clicked cell itself** (if neighbors are 0) or the **up neighbor** (if neighbor is 1). When **g2 is clicked on 1**, it flips the **up neighbor**.
- **Application**: 
  - If a **g2** button is clicked:
    - **Original value 0**: Flip the **clicked cell itself** (unless the up neighbor is 1, in which case flip the up neighbor).
    - **Original value 1**: Flip the **up neighbor** (if valid).

#### **Glyph g3 (buttons D, E, I)**
- **Evidence**: 
  - Clicking **D (g3)** when it was **1** flipped **D** itself (step 2).
- **Inferred Rule**: 
  - When **g3 is clicked on 1**, it flips the **clicked cell itself**.
- **Application**: 
  - If a **g3** button is clicked and its original value is **1**, flip the **clicked cell itself**.

#### **Unresolved Cases**
- **g1**: The rule for **g1** when clicked on **1** is ambiguous due to conflicting neighbor flips (left vs. below). More data is needed to confirm the exact stencil.
- **g2**: The rule for **g2** when clicked on **0** depends on the up neighbor's value, but this interaction is not fully tested in the provided trajectory.

#### **Usage**
- Apply the rules **simultaneously** using the **original board state** before the click.
- **Clip at boundaries** (e.g., no neighbor for edge cells).
- **Do not trigger chained clicks** (e.g., avoid applying rules to cells modified by the same click).

**Trajectory Support**: 
- **g1**: Trajectory H13, steps 5 and 6.
- **g2**: Trajectory H13, steps 1, 3, and 7.
- **g3**: Trajectory H13, step 2.
