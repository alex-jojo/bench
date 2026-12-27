

### Skill Output

When a cell is clicked, its value is flipped (0 becomes 1, 1 becomes 0), and no neighboring cells are affected. This rule applies to all glyphs (g1, g2, g3) regardless of their initial state. The transition is determined solely by the clicked cell's value, with no changes to adjacent cells. This behavior is consistent across all observed trajectories, where clicking a cell only toggles its own state without altering neighboring cells.

---

### Supported Rules

**Glyph g1**  
- Clicking a cell with glyph g1 flips its value (0 → 1 or 1 → 0).  
- No neighboring cells are modified.  

**Glyph g2**  
- Clicking a cell with glyph g2 flips its value (0 → 1 or 1 → 0).  
- No neighboring cells are modified.  

**Glyph g3**  
- Clicking a cell with glyph g3 flips its value (0 → 1 or 1 → 0).  
- No neighboring cells are modified.  

---

### Application Procedure

1. **Identify the clicked cell** and its current value (0 or 1).  
2. **Flip the value** of the clicked cell (0 → 1 or 1 → 0).  
3. **No neighboring cells** are modified.  
4. **Repeat** for subsequent clicks, applying the same rule independently of the goal or remaining clicks.  

This skill is derived from consistent observations across all trajectories, where clicking any glyph toggles the cell's value without affecting its neighbors. No exceptions or additional rules were found in the provided data.