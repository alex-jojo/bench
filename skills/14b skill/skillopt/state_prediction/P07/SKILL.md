

**Glyph Transition Rules**

- **g1**: Clicking any cell (0 or 1) flips the cell's value. No neighbors are affected (stencil: self). Note: Inconsistent application observed in some steps.

- **g2**: When clicked:
  - If cell value is **0**: Flip the cell to 1. Set the **right neighbor** to 1 (if in bounds). Neighbor_table_00_01_10_11 = 1.
  - If cell value is **1**: Flip the cell to 0. Set the **right neighbor** to 0 (if in bounds). Neighbor_table_00_01_10_11 = 0.

- **g3**: When clicked:
  - If cell value is **0**: Flip the cell to 1. Set the **left neighbor** to 1 (if in bounds). Neighbor_table_00_01_10_11 = 1.
  - If cell value is **1**: Flip the cell to 0. Set the **left neighbor** to 0 (if in bounds). Neighbor_table_00_01_10_11 = 0.
