---
name: state-prediction-p06-h03
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### Glyph g1
**Rule:** When a cell with glyph `g1` is clicked:
- If the cell is `1` before the click, it flips to `0`, and the cell to the **right** (if within bounds) also flips to `0`.
- If the cell is `0` before the click, it flips to `1`, and the cell to the **right** (if within bounds) flips to `0`.

**Supporting Evidence:**
- **Step 2 (click E, g1=1):** E (1→0) and F (1→0) flipped.
- **Step 3 (click G, g1=0):** G (0→1) and H (0→0) flipped.
- **Boundary Test:** If a rightmost cell (e.g., C) is clicked with g1=0, it would flip to 1, and no right neighbor would be affected.

#### Glyph g2
**Rule:** When a cell with glyph `g2` is clicked:
- If the cell is `0` before the click, it flips to `1`, and the cell **above** (if within bounds) also flips to `1`.
- If the cell is `1` before the click, the effect is **untested** (no observed examples).

**Supporting Evidence:**
- **Step 4 (click H, g2=0):** H (0→1) and E (0→1) flipped.
- **Boundary Test:** If a top-row cell (e.g., B) is clicked with g2=0, it would flip to 1, and no cell above would be affected.

#### Glyph g3
**Rule:** When a cell with glyph `g3` is clicked:
- It **toggles** its own value (0→1 or 1→0).
- **No other cells** are affected.

**Supporting Evidence:**
- **Step 1 (click B, g3=1):** B (1→0).
- **Step 5 (click F, g3=0):** F (0→1).

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's state** (0 or 1) before the click.
3. **Apply the glyph-specific rule**:
   - **g1:** Flip the clicked cell and its right neighbor (if in bounds) as per its state.
   - **g2:** Flip the clicked cell and its upper neighbor (if in bounds) if the cell was 0.
   - **g3:** Toggle the clicked cell alone.
4. **Clip changes at board boundaries** (no out-of-bounds modifications).
5. **Update the board state** with all changes applied simultaneously.

---

### Unresolved Cases
- **g2 (state=1):** No observed examples to confirm behavior.
- **g1 (right neighbor boundary):** Assumed to have no effect if the right neighbor is out of bounds (e.g., column 3).
- **g2 (upper neighbor boundary):** Assumed to have no effect if the upper neighbor is out of bounds (e.g., row 1).
