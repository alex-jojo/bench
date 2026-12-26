

### Skill for Instance P04

#### Glyph g1
- **Effect**: Clicking a cell with glyph `g1` flips the value of the clicked cell only.
- **Supporting Evidence**:
  - **H02**: Clicking D (g1) changes it from `1` to `0` (step 1).
  - **H06**: Clicking D (g1) changes it from `0` to `1` (step 1).
  - **H07**: Clicking D (g1) changes it from `0` to `1` (step 1).
  - **H09**: Clicking I (g1) changes it from `0` to `1` (step 1).
- **Application**: When a cell with glyph `g1` is clicked, flip its value independently of its neighbors.

---

#### Glyph g2
- **Effect**: Clicking a cell with glyph `g2` flips the value of the clicked cell only.
- **Supporting Evidence**:
  - **H01**: Clicking H (g2) changes it from `1` to `0` (step 1).
  - **H02**: Clicking H (g2) changes it from `0` to `1` (step 1).
  - **H03**: Clicking B (g2) changes it from `1` to `0` (step 2).
  - **H04**: Clicking B (g2) changes it from `1` to `0` (step 1).
- **Application**: When a cell with glyph `g2` is clicked, flip its value independently of its neighbors.

---

#### Glyph g3
- **Effect**: Clicking a cell with glyph `g3` flips the value of the clicked cell **and its immediate left neighbor** (if within bounds).
- **Supporting Evidence**:
  - **H01**: Clicking E (g3) flips E (from `1` to `0`) and its left neighbor D (from `0` to `1`) (step 2).
  - **H03**: Clicking C (g3) flips C (from `1` to `0`) and its left neighbor B (from `1` to `0`) (step 3).
  - **H07**: Clicking E (g3) flips E (from `0` to `1`) and its left neighbor D (from `0` to `1`) (step 6).
  - **H09**: Clicking C (g3) flips C (from `0` to `1`) and its left neighbor B (from `0` to `1`) (step 3).
- **Application**: When a cell with glyph `g3` is clicked, flip the clicked cell and its left neighbor (if within the grid). If the clicked cell is in the leftmost column, only the clicked cell is flipped.

---

### Notes on Uncertainty
- **Glyph g3**: No observed case where a `g3` cell is clicked in the leftmost column (A, D, or G). If such a click occurs, only the clicked cell is flipped (no left neighbor). This is inferred from the rule's consistency with existing data.
- **Glyphs g1 and g2**: No evidence of neighbor effects, so their rules are confidently limited to flipping the clicked cell only.