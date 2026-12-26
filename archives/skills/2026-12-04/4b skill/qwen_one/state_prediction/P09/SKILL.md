

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (Cells D, E, I)**
- **Rule**: Clicking a cell with glyph **g1** toggles the cell **and its adjacent cells** (up, down, left, right), **clipped at board boundaries**.
- **Examples**:
  - Clicking **D (g1)** toggles **D**, **E**, and **G** (adjacent cells).
  - Clicking **E (g1)** toggles **E**, **D**, **F**, **B**, and **H** (adjacent cells).
  - Clicking **I (g1)** toggles **I**, **H**, and **G** (adjacent cells).

#### **Glyph g2 (Cells A, C, F)**
- **Rule**: Clicking a cell with glyph **g2** toggles the cell **and its adjacent cells** (up, down, left, right), **clipped at board boundaries**.
- **Examples**:
  - Clicking **F (g2)** toggles **F**, **E**, **G**, and **C** (adjacent cells).
  - Clicking **A (g2)** toggles **A**, **B**, and **D** (adjacent cells).
  - Clicking **C (g2)** toggles **C**, **B**, **D**, and **F** (adjacent cells).

#### **Glyph g3 (Cells B, G, H)**
- **Rule**: Clicking a cell with glyph **g3** toggles the cell **and its adjacent cells** (up, down, left, right), **clipped at board boundaries**.
- **Examples**:
  - Clicking **B (g3)** toggles **B**, **A**, **C**, and **H** (adjacent cells).
  - Clicking **G (g3)** toggles **G**, **F**, **H**, and **D** (adjacent cells).
  - Clicking **H (g3)** toggles **H**, **G**, **I**, and **B** (adjacent cells).

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Determine the cell's position** on the 3x3 grid (A-I).
3. **Apply the rule**:
   - Toggle the **clicked cell**.
   - Toggle **adjacent cells** (up, down, left, right) if they exist within the board.
4. **Apply all changes simultaneously** using the original board state before the click.
5. **Clip at board boundaries** (e.g., edge cells only toggle existing neighbors).

---

### **Supporting Evidence**
- **g1**: Trajectories H02, H03, H06 show toggling of the clicked cell and adjacent cells.
- **g2**: Trajectory H03 shows toggling of F (g2) and adjacent cells (E, G, C).
- **g3**: Trajectory H02 shows toggling of G (g3) and adjacent cells (F, H, D).

### **Unresolved Cases**
- **g1** behavior is inconsistent in some cases (e.g., clicking E in H07 only toggles E), but this may be due to the board state or edge cases not fully covered by the rule. Further data is needed to resolve discrepancies.