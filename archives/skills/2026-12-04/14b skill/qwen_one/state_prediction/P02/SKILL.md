

### Reusable Skill for Glyph Transition Rules

#### **g1: Toggle the clicked cell**
- **Evidence**: 
  - In **H01**, clicking **E (g2)** toggles E from 1 to 0.
  - In **H02**, clicking **F (g1)** toggles F from 0 to 1.
  - In **H04**, clicking **A (g1)** toggles A from 0 to 1.
  - In **H06**, clicking **C (g2)** toggles C from 1 to 0.
  - In **H08**, clicking **F (g1)** toggles F from 1 to 0.
  - In **H12**, clicking **F (g1)** toggles F from 1 to 0.
- **Application**: When a cell with glyph `g1` is clicked, its value is toggled (0→1 or 1→0). No neighboring cells are affected.

#### **g2: Toggle the clicked cell**
- **Evidence**:
  - In **H01**, clicking **E (g2)** toggles E from 1 to 0.
  - In **H03**, clicking **G (g3)** toggles G from 1 to 0.
  - In **H05**, clicking **D (g2)** toggles D from 0 to 1.
  - In **H06**, clicking **C (g2)** toggles C from 1 to 0.
  - In **H07**, clicking **C (g2)** toggles C from 1 to 0.
  - In **H10**, clicking **D (g2)** toggles D from 1 to 0.
- **Application**: When a cell with glyph `g2` is clicked, its value is toggled. No neighboring cells are affected.

#### **g3: Toggle the clicked cell**
- **Evidence**:
  - In **H01**, clicking **G (g3)** toggles G from 1 to 0.
  - In **H02**, clicking **G (g3)** toggles G from 1 to 0.
  - In **H03**, clicking **G (g3)** toggles G from 1 to 0.
  - In **H06**, clicking **B (g3)** toggles B from 0 to 1.
  - In **H07**, clicking **B (g3)** toggles B from 1 to 0.
  - In **H08**, clicking **I (g3)** toggles I from 1 to 0.
- **Application**: When a cell with glyph `g3` is clicked, its value is toggled. No neighboring cells are affected.

---

### **Unresolved Cases**
- The problem statement mentions that clicking a 0 or 1 may affect neighboring cells differently for the same glyph. However, **no evidence in the provided trajectories** shows this behavior. All observed transitions only involve the clicked cell itself.
- **Uncertainty**: The rules inferred here (toggling only the clicked cell) are consistent with all observed data, but the problem’s hint about differing neighbor effects for 0/1 is not reflected in the trajectories. This could imply either:
  1. The data is incomplete, or
  2. The rules are indeed as simple as toggling the clicked cell for all glyphs.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Toggle the value** of the clicked cell (0→1 or 1→0).
3. **Apply the change simultaneously** to all clicked cells (if multiple cells are clicked in the same step) using the **original board state** before any changes.
4. **Clip at board boundaries** (no out-of-bound effects).
5. **Do not trigger chained clicks** (no automatic follow-up actions).

This rule applies universally to all glyphs and boards, as per the observed transitions.