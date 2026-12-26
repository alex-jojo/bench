---
name: state-prediction-p05-h11
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3
---

### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Effect**: When clicked, the clicked cell is flipped. If the clicked cell was originally **1**, the **down neighbor** is also flipped based on its original value.
  - **Neighbor Table**:
    - (1, 0) → 1 (flip 0 to 1)
    - (1, 1) → 0 (flip 1 to 0)
  - **Evidence**:
    - **Trajectory H11, Step 1**: Clicking **B (g1)** (original value 1) flipped **E (down neighbor)** from 0 to 1.
    - **Trajectory H11, Step 2**: Clicking **F (g1)** (original value 1) flipped **I (down neighbor)** from 1 to 0.

#### **Glyph g2**
- **Effect**: When clicked, the clicked cell is flipped. If the clicked cell was originally **1**, the **right neighbor** is also flipped based on its original value.
  - **Neighbor Table**:
    - (1, 0) → 1 (flip 0 to 1)
    - (1, 1) → 0 (flip 1 to 0)
  - **Evidence**:
    - **Trajectory H11, Step 3**: Clicking **G (g2)** (original value 1) flipped **H (right neighbor)** from 1 to 0.
    - **Trajectory H11, Step 5**: Clicking **G (g2)** (original value 0) only flipped the clicked cell (no neighbor changes).
    - **Note**: In **Trajectory H11, Step 7**, clicking **G (g2)** (original value 1) did **not** flip **H (right neighbor)** (1 → 1). This discrepancy may indicate an unobserved condition or a boundary effect not captured in the data.

#### **Glyph g3**
- **Effect**: When clicked, the clicked cell is flipped. If the clicked cell was originally **1**, the **right neighbor** is also flipped based on its original value.
  - **Neighbor Table**:
    - (1, 0) → 1 (flip 0 to 1)
    - (1, 1) → 0 (flip 1 to 0)
  - **Evidence**:
    - **Trajectory H11, Step 4**: Clicking **D (g3)** (original value 1) flipped **E (right neighbor)** from 1 to 0.
    - **Trajectory H11, Step 6**: Clicking **I (g3)** (original value 0) only flipped the clicked cell (no neighbor changes).

---

### **Application Procedure**
1. **Identify the glyph** of the clicked button.
2. **Flip the clicked cell** (0 ↔ 1).
3. **If the clicked cell was originally 1**, apply the glyph-specific neighbor rule:
   - **g1**: Flip the **down neighbor**.
   - **g2**: Flip the **right neighbor**.
   - **g3**: Flip the **right neighbor**.
4. **Use the original board state** for all updates; apply changes simultaneously.
5. **Clip at board boundaries** (e.g., no effect for edge cells with no neighbors).

---

### **Unresolved Cases**
- **g2**: In **Trajectory H11, Step 7**, clicking **G (g2)** (original value 1) did not flip **H (right neighbor)** despite the expected behavior. This could be due to an unobserved condition (e.g., neighbor value 1 → 1), a boundary effect, or an error in the recorded observation. Further data is needed to confirm the rule definitively.
