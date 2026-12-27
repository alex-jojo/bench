

### Skill Output

**State-Transition Rules for Glyphs g1, g2, and g3**

#### **Glyph g1**
- **Cell Click Rule**: When a cell with glyph g1 is clicked, it **flips** (0 → 1 or 1 → 0).
- **Neighbor Rule**: For each neighbor, the final value is determined by the original clicked value and neighbor value as follows:
  - (clicked=0, neighbor=0) → 0  
  - (clicked=0, neighbor=1) → 1  
  - (clicked=1, neighbor=0) → 1  
  - (clicked=1, neighbor=1) → 0  
  - **Interpretation**: Neighbors are flipped only if the clicked cell is 1 and the neighbor is 1. Otherwise, they remain unchanged.

#### **Glyph g2**
- **Cell Click Rule**: When a cell with glyph g2 is clicked, it **flips** (0 → 1 or 1 → 0).
- **Neighbor Rule**: For each neighbor, the final value is always **1**, regardless of the original clicked or neighbor values.
  - (clicked=0, neighbor=0) → 1  
  - (clicked=0, neighbor=1) → 1  
  - (clicked=1, neighbor=0) → 1  
  - (clicked=1, neighbor=1) → 1  
  - **Interpretation**: All neighbors are **forced to 1** when a g2 cell is clicked.

#### **Glyph g3**
- **Cell Click Rule**: When a cell with glyph g3 is clicked, it **flips** (0 → 1 or 1 → 0).
- **Neighbor Rule**: For each neighbor, the final value is determined by the original clicked value and neighbor value as follows:
  - (clicked=0, neighbor=0) → 0  
  - (clicked=0, neighbor=1) → 1  
  - (clicked=1, neighbor=0) → 0  
  - (clicked=1, neighbor=1) → 1  
  - **Interpretation**: Neighbors are flipped only if the clicked cell is 1 and the neighbor is 0. Otherwise, they remain unchanged.

---

**Application Procedure**  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the cell flip rule**: Toggle the clicked cell's value.  
4. **For each neighbor**:  
   - Use the neighbor's original value and the clicked cell's original value to determine the neighbor's final value based on the glyph's neighbor_table.  
   - **Clip at board boundaries** and **ignore cells not in the stencil** (e.g., self-stencil has no neighbors).  
5. **Update the board** simultaneously using the original state before the click.  

**Supporting Evidence**  
- **g1**: Confirmed in trajectories H01, H02, and H03.  
- **g2**: Confirmed in trajectories H03 and H05.  
- **g3**: Confirmed in trajectories H02 and H06.  

**Unresolved Cases**  
- No conflicting evidence for rules. All trajectories align with the inferred rules.