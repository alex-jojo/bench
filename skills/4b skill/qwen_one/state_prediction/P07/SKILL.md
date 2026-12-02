

### Skill Output

**Rules for Glyphs g1, g2, and g3:**

#### **g1**
- **Action**: Clicking a g1 cell toggles itself and the cell to the **right** (if within bounds).
  - **Example**: Clicking G (g1) toggles G and H.
  - **Example**: Clicking I (g1) toggles I only (no cell to the right).

#### **g2**
- **Action**: Clicking a g2 cell toggles itself and the cell to the **left** (if within bounds).
  - **Example**: Clicking A (g2) toggles A only (no cell to the left).
  - **Example**: Clicking H (g2) toggles H and G.
  - **Example**: Clicking F (g2) toggles F and E.

#### **g3**
- **Action**: Clicking a g3 cell toggles itself and the cell to the **left** (if within bounds).
  - **Example**: Clicking B (g3) toggles B and A.
  - **Example**: Clicking E (g3) toggles E and D.
  - **Example**: Clicking D (g3) toggles D and C.

---

**Application Procedure:**

1. **Identify the glyph of the clicked cell** (g1, g2, or g3).
2. **Determine the current state** (0 or 1) of the clicked cell and its neighbors.
3. **Apply the rule**:
   - **g1**: Toggle the clicked cell and the cell to its right.
   - **g2**: Toggle the clicked cell and the cell to its left.
   - **g3**: Toggle the clicked cell and the cell to its left.
4. **Clip at boundaries**: If the cell to the left/right is out of bounds, only toggle the clicked cell.
5. **Apply changes simultaneously** using the original board state before the click.

**Note**: Rules apply independently of the goal or remaining clicks. Transitions are applied to the original board state, and only every other cell is changed (as per the problem's constraints). Unresolved cases (e.g., H04's first step) may require further analysis.