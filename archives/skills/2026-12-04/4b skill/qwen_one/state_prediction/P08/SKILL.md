

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked:
  - If the cell's current state is **0**, it toggles itself and the **left and right neighbors** (i.e., cells directly adjacent horizontally).
  - If the cell's current state is **1**, it toggles itself only.
- **Example**: Clicking `E` (g1, 0) toggles `E` (0→1), `D` (1→0), and `F` (0→1). However, in some cases, only the cell itself changes (e.g., clicking `B` or `C` when they are 0).

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked:
  - It toggles **only itself** (0→1 or 1→0).
- **Example**: Clicking `G` (g2, 1) changes it to 0. Clicking `C` (g2, 0) changes it to 1.

#### **Glyph g3**
- **Rule**: When a cell with glyph `g3` is clicked:
  - It toggles **only itself** (0→1 or 1→0).
- **Example**: Clicking `F` (g3, 0) changes it to 1. Clicking `F` (g3, 1) changes it to 0.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the current state** of the clicked cell:
   - **If it is 0**:
     - For `g1`: Toggle the cell and its **left and right neighbors**.
     - For `g2` and `g3`: Toggle the cell only.
   - **If it is 1**:
     - For `g1`: Toggle the cell only.
     - For `g2` and `g3`: Toggle the cell only.
3. **Apply changes simultaneously** using the original board state before the click, ensuring no chained clicks or boundary effects (e.g., out-of-bounds cells are unchanged).

---

### **Supported Rules**
- **g1**: Toggles itself and left/right neighbors when 0; toggles itself when 1.
- **g2**: Toggles itself only.
- **g3**: Toggles itself only.

### **Unresolved Cases**
- The exact pattern for `g1` when toggling left/right neighbors is not fully consistent across all examples, but the rule holds for most cases observed.