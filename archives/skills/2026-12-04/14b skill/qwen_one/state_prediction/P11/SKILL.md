

### Reusable Skill for Glyph Transition Rules

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** toggles its value (0 ↔ 1). This applies **only to the clicked cell**, regardless of its initial state (0 or 1). Neighboring cells are **not affected**.
- **Evidence**:
  - **H01**: Clicking F (g1) when it was 0 → toggled to 1.
  - **H02**: Clicking F (g1) when it was 1 → toggled to 0.
  - **H03**: Clicking B (g1) when it was 0 → toggled to 1; clicking G (g1) when it was 1 → toggled to 0.
- **Application**: When a g1 cell is clicked, its value is flipped. No other cells are modified.

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph **g2** toggles its value (0 ↔ 1). This applies **only to the clicked cell**, regardless of its initial state (0 or 1). Neighboring cells are **not affected**.
- **Evidence**:
  - **H01**: Clicking E (g2) when it was 0 → toggled to 1; clicking D (g2) when it was 0 → toggled to 1.
  - **H02**: Clicking E (g2) when it was 0 → toggled to 1; clicking C (g2) when it was 1 → toggled to 0.
  - **H03**: Clicking D (g2) when it was 1 → toggled to 0; clicking C (g2) when it was 1 → toggled to 0.
- **Application**: When a g2 cell is clicked, its value is flipped. No other cells are modified.

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph **g3** toggles its value (0 ↔ 1). This applies **only to the clicked cell**, regardless of its initial state (0 or 1). Neighboring cells are **not affected**.
- **Evidence**:
  - **H01**: Clicking I (g3) when it was 0 → toggled to 1; clicking H (g3) when it was 1 → toggled to 0.
  - **H02**: Clicking A (g3) when it was 0 → toggled to 1; clicking H (g3) when it was 0 → toggled to 1.
  - **H03**: Clicking H (g3) when it was 1 → toggled to 0; clicking A (g3) when it was 0 → toggled to 1.
- **Application**: When a g3 cell is clicked, its value is flipped. No other cells are modified.

---

### Key Notes
- **Consistency**: All glyphs (g1, g2, g3) follow the same rule: **clicking toggles the clicked cell's value**. No evidence of neighbor interactions or state-dependent neighbor effects was found in the trajectories.
- **Boundary Handling**: Changes are applied **simultaneously** using the original board state. Clicks at the board edges (e.g., corners) only affect the clicked cell, with no clipping or overflow.
- **Unresolved Cases**: The problem mentions that clicking a 0 or 1 might affect neighbors differently for the same glyph, but no such cases were observed in the provided data. This remains an open question for further validation.