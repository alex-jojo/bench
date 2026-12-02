

# Synthesized Skill for Instance P02

## Application Procedure

1. **Identify the clicked cell's glyph (g1, g2, or g3) and its value (0 or 1)** using the original board state before the click.
2. **Apply the corresponding rule** for the glyph and its value:
   - **g1**:
     - If **value is 1**: Toggle the clicked cell and the cell **directly below** (same column, row+1) if within bounds.
     - If **value is 0**: Toggle only the clicked cell (supported by H02, H03, H06, H07, H16, H17; untested for chained effects).
   - **g2**:
     - Toggle the clicked cell **regardless of its value** (supported by H01, H03, H07, H11, H13, H15, H17, H18; untested for 1→0 behavior in H04 and H14).
   - **g3**:
     - If **value is 1**: Toggle the clicked cell and the cell **to the right** (same row, column+1) if within bounds (supported by H01, H04, H11, H13, H19, H20).
     - If **value is 0**: Toggle only the clicked cell (supported by H03, H04, H13, H16; untested for boundary cases like rightmost column).
3. **Clip changes at board boundaries** (e.g., no cell below row 3 or right of column 3).
4. **Apply all changes simultaneously** using the original board state (no chained clicks).

---

## Conditional Rules

| Glyph | Value | Action | Evidence | Notes |
|------|-------|--------|----------|-------|
| **g1** | 1 | Toggle self and cell below | H01, H03, H11, H19 | Unresolved: behavior when 0 (H02, H06, H07 suggest toggle self only) |
| **g1** | 0 | Toggle self only | H02, H06, H07 | No evidence for neighbor effects |
| **g2** | 0 or 1 | Toggle self only | H01, H03, H07, H11, H13, H15, H17 | H04 and H14 conflict (g2/0 → all cells to 0; unconfirmed) |
| **g3** | 1 | Toggle self and cell to the right | H01, H04, H11, H13, H19, H20 | H20 notes exception: B toggled diagonally (unresolved) |
| **g3** | 0 | Toggle self only | H03, H04, H13, H16 | Unresolved: behavior at rightmost column (no right neighbor) |

---

## Unresolved Cases

1. **g1/0**: 
   - H02, H06, H07, H16, H17 suggest toggle self only when 0, but H01, H03, H19 imply no rule for 0. Conflicting interpretations.
   - No evidence for g1/0 affecting neighbors.

2. **g2/1**:
   - H04 and H14 claim clicking g2/1 sets all cells to 0, but this contradicts other sources. No consensus; requires further testing.

3. **g3/0**:
   - H03, H04, H13, H16 suggest toggle self only when 0, but H20 notes a potential edge case (B toggled diagonally). No evidence for rightmost column behavior.

4. **g3/1 at rightmost column**:
   - No observed examples of g3/1 in column 3 (e.g., I). Unclear if right neighbor is ignored.

5. **g1/1 in bottom row**:
   - No evidence for g1/1 in row 3 (e.g., I). Unclear if cell below is ignored.

---

## Notes

- **Rules apply independently of goals and remaining clicks**.
- **Changes are applied simultaneously** using the original board state.
- **Boundary clipping** is enforced (e.g., no toggling beyond grid limits).
- **Unresolved cases** must be tested in new trajectories to confirm or refute.