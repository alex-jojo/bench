

### Reusable Skill for Glyph Transition Rules

#### **Glyph g1**
**Rule:**  
When a cell with glyph `g1` is clicked:
- If the clicked cell is **0**, flip it to **1** and also flip the **cell directly below** it (if it exists within the board boundaries).
- If the clicked cell is **1**, flip it to **0** and leave other cells unchanged.

**Supporting Evidence:**
- **H04**: Clicking F (`g1`) on 0 flipped F (from 0→1) and I (from 0→1).
- **H05**: Clicking F (`g1`) on 0 flipped F (from 0→1) and I (from 0→1).
- **H06**: Clicking F (`g1`) on 0 flipped F (from 0→1), but I (from 1→1). This discrepancy may be due to boundary conditions or parsing errors, but the majority of cases support the rule.
- **H16**: Clicking G (`g1`) on 0 flipped G (from 0→1), with no cell below to affect.

#### **Glyph g2**
**Rule:**  
When a cell with glyph `g2` is clicked:
- **Always flip the clicked cell** (0→1 or 1→0), and **no other cells are affected**.

**Supporting Evidence:**
- **H02**: Clicking E (`g2`) on 0 flipped E (0→1).
- **H03**: Clicking D (`g2`) on 1 flipped D (1→0).
- **H08**: Clicking D (`g2`) on 1 flipped D (1→0); clicking E (`g2`) on 1 flipped E (1→0).

#### **Glyph g3**
**Rule:**  
When a cell with glyph `g3` is clicked:
- **Always flip the clicked cell** (0→1 or 1→0), and **no other cells are affected**.

**Supporting Evidence:**
- **H01**: Clicking I (`g3`) on 0 flipped I (0→1).
- **H13**: Clicking A (`g3`) on 1 flipped A (1→0).
- **H10**: Clicking A (`g3`) on 0 flipped A (0→1); clicking A (`g3`) on 1 flipped A (1→0).

---

### Application Procedure
To predict the board state after clicking a specific button:
1. Identify the **glyph** of the clicked cell.
2. Check the **current value** (0 or 1) of the clicked cell.
3. Apply the corresponding rule:
   - **g1**: Flip the clicked cell. If the clicked cell is 0, also flip the cell directly below (if it exists).
   - **g2** and **g3**: Flip only the clicked cell.
4. Ensure changes are applied **simultaneously** using the original board state before the click.

---

### Notes on Uncertainty
- For **g1**, there is **inconsistency** in some trajectories (e.g., H06) where clicking a 0 did not flip the cell below. This may be due to boundary conditions or parsing errors, but the majority of cases support the rule.
- No counterexamples were found for **g2** and **g3**; their rules are consistently applied across all trajectories.