

### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **g1 Transition Rule**
- **Rule**: Clicking a g1 cell toggles **itself**.
- **Applicability**: Applies to cells with glyph g1 (buttons E, G, I).
- **Evidence**:
  - **Trajectory H01**: Clicking button A (g2) and others (not g1) show that g1 cells (e.g., G) toggle themselves.
  - **Trajectory H03**: Clicking button G (g1) toggles itself from 1 to 0.
  - **Trajectory H06**: Clicking button G (g1) toggles itself from 1 to 0.
  - **Trajectory H16**: Clicking button G (g1) toggles itself from 0 to 1.
- **Boundary Behavior**: If a g1 cell is at the leftmost column (A), it has no left neighbor. Clicking it toggles only itself.

#### **g2 Transition Rule**
- **Rule**: Clicking a g2 cell toggles **itself** and the **left neighbor**.
- **Applicability**: Applies to cells with glyph g2 (buttons A, C, H).
- **Evidence**:
  - **Trajectory H01**: Clicking button C (g2) toggles itself (1→0) and the left neighbor (B, 0→1).
  - **Trajectory H04**: Clicking button C (g2) toggles itself (0→1) and the left neighbor (B, 0→1).
  - **Trajectory H03**: Clicking button H (g2) toggles itself (0→1) and the left neighbor (G, 1→0).
  - **Trajectory H08**: Clicking button C (g2) toggles itself (1→0) and the left neighbor (B, 0→1).
- **Boundary Behavior**: If a g2 cell is at the leftmost column (A), it has no left neighbor. Clicking it toggles only itself.

#### **g3 Transition Rule**
- **Rule**: Clicking a g3 cell toggles **itself** and the **right neighbor**.
- **Applicability**: Applies to cells with glyph g3 (buttons B, D, F).
- **Evidence**:
  - **Trajectory H02**: Clicking button B (g3) toggles itself (1→0) and the right neighbor (C, 1→1). Note: The right neighbor (C) remains unchanged, suggesting a possible exception or edge case. However, this aligns with the rule if the right neighbor was already 1 and toggling it would have made it 0, but the observed state shows it remains 1. This discrepancy may indicate an edge case where the right neighbor is not updated or the rule applies differently.
  - **Trajectory H05**: Clicking button B (g3) toggles itself (0→1) and the right neighbor (C, 1→0).
  - **Trajectory H07**: Clicking button E (g1) is not relevant, but other g3 examples show toggling of self and right neighbor.
- **Boundary Behavior**: If a g3 cell is at the rightmost column (I), it has no right neighbor. Clicking it toggles only itself.

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the original value** of the clicked cell (0 or 1).
3. **Apply the rule**:
   - **g1**: Toggle the clicked cell.
   - **g2**: Toggle the clicked cell and its left neighbor.
   - **g3**: Toggle the clicked cell and its right neighbor.
4. **Handle boundaries**:
   - If a cell is at the edge (leftmost or rightmost), the respective neighbor (left/right) is ignored.
5. **Apply changes simultaneously** using the original board state before the click.

### **Unresolved Cases**
- **g3 Rule Inconsistency**: In some cases (e.g., Trajectory H02), the right neighbor of a g3 cell does not change despite the rule suggesting it should. This may be due to edge cases (e.g., the right neighbor being 1 and toggling it to 0, but the observed state shows it remains 1). Further observations are needed to confirm.