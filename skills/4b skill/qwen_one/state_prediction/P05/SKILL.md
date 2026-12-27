

### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0→1 or 1→0), and its **right and down neighbors** are flipped **only if the clicked cell was 1**.
- **Evidence**:
  - **Trajectory H01**: Clicking **B (g1)** (value 1) flips it to 0, and its right neighbor **C (1→0)** and down neighbor **D (0→1)** change.
  - **Trajectory H02**: Clicking **B (g1)** (value 0) flips it to 1, and no neighbors change (as per the after state).
  - **Trajectory H03**: Clicking **B (g1)** (value 0) flips it to 1, and no neighbors change.
  - **Trajectory H05**: Clicking **B (g1)** (value 0) flips it to 1, and no neighbors change.
  - **Trajectory H07**: Clicking **B (g1)** (value 1) flips it to 0, and its right neighbor **C (1→0)** and down neighbor **D (0→1)** change.

#### **Glyph g2**
- **Rule**: When clicked, the cell **flips**, and its **right and down neighbors** are flipped **only if the clicked cell was 0**.
- **Evidence**:
  - **Trajectory H03**: Clicking **A (g2)** (value 1) flips it to 0, and no neighbors change.
  - **Trajectory H05**: Clicking **C (g2)** (value 0) flips it to 1, and its down neighbor **F (1→0)** changes.
  - **Trajectory H01**: Clicking **G (g2)** (value 0) flips it to 1, and its right neighbor **H (1→0)** changes.
  - **Trajectory H04**: Clicking **G (g2)** (value 0) flips it to 1, and its right neighbor **H (1→0)** changes.
  - **Trajectory H08**: Clicking **A (g2)** (value 0) flips it to 1, and no neighbors change.

#### **Glyph g3**
- **Rule**: When clicked, the cell **flips**, and its **right neighbor** is flipped **if the clicked cell was 1**, and the **down neighbor** is flipped **if the clicked cell was 0**.
- **Evidence**:
  - **Trajectory H01**: Clicking **E (g3)** (value 1) flips it to 0, and its right neighbor **F (0→1)** changes.
  - **Trajectory H04**: Clicking **E (g3)** (value 1) flips it to 0, and its right neighbor **F (1→0)** changes.
  - **Trajectory H05**: Clicking **D (g3)** (value 1) flips it to 0, and its right neighbor **E (0→1)** changes.
  - **Trajectory H06**: Clicking **D (g3)** (value 1) flips it to 0, and its right neighbor **E (1→0)** changes.
  - **Trajectory H09**: Clicking **E (g3)** (value 1) flips it to 0, and its right neighbor **F (0→1)** changes.

---

### **Application Procedure**
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).
2. **Check the current state of the clicked cell and its neighbors** (right and down for g1/g2, right for g3).
3. **Apply the rule**:
   - **g1**: Flip the cell. If the cell was 1, flip its right and down neighbors.
   - **g2**: Flip the cell. If the cell was 0, flip its right and down neighbors.
   - **g3**: Flip the cell. If the cell was 1, flip its right neighbor. If the cell was 0, flip its down neighbor.
4. **Update the board simultaneously** using the original state before the click.

**Note**: Rules apply independently of the goal, and changes are applied to the original board state.