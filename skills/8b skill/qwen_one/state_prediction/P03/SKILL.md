

### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a g1 cell flips its value (0 → 1, 1 → 0). No neighboring cells are affected.
- **Evidence**: 
  - In **H02**, clicking B (g1, value 0) flipped it to 1, and neighbors (A, C, E) remained unchanged.
  - In **H05**, clicking H (g1, value 0) flipped it to 1, and neighbors (G, I, E) remained unchanged.
  - In **H09**, clicking H (g1, value 0) flipped it to 1, and neighbors (G, I, E) remained unchanged.
  - In **H19**, clicking H (g1, value 0) flipped it to 1, and neighbors (G, I, E) remained unchanged.

#### **Glyph g2**
- **Rule**: Clicking a g2 cell flips its value (0 → 1, 1 → 0). No neighboring cells are affected.
- **Evidence**: 
  - In **H01**, clicking C (g2, value 0) flipped it to 1, and neighbors (B, F, I) remained unchanged.
  - In **H03**, clicking F (g2, value 0) flipped it to 1, and neighbors (E, I, C) remained unchanged.
  - In **H04**, clicking A (g2, value 0) flipped it to 1, and neighbors (B, D) remained unchanged.
  - In **H16**, clicking C (g2, value 0) flipped it to 1, and neighbors (B, F) remained unchanged.

#### **Glyph g3**
- **Rule**: Clicking a g3 cell flips its value (0 → 1, 1 → 0). No neighboring cells are affected.
- **Evidence**: 
  - In **H01**, clicking E (g3, value 1) flipped it to 0, and neighbors (D, F, B, H) remained unchanged.
  - In **H02**, clicking G (g3, value 0) flipped it to 1, and neighbors (D, H) remained unchanged.
  - In **H05**, clicking G (g3, value 1) flipped it to 0, and neighbors (D, H) remained unchanged.
  - In **H07**, clicking H (g3, value 0) flipped it to 1, and neighbors (G, I) remained unchanged.

---

### **Application Procedure**
1. **Identify the Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).
2. **Check Current Value**: Note the current value (0 or 1) of the clicked cell.
3. **Flip the Cell**: Toggle the clicked cell's value (0 → 1 or 1 → 0).
4. **Leave Neighbors Unchanged**: No other cells are affected.

#### **Unresolved Cases**
- The initial statement about differing effects on neighbors for the same glyph (e.g., clicking 0 vs. 1) was not observed in the provided trajectories. All examples show that clicking any glyph only affects the clicked cell itself, with no neighbor changes. This may indicate a limitation in the provided data or a simplification in the rules.