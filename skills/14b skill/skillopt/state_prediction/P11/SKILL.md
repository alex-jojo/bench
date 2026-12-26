

**Glyph Transition Rules with Neighbor Tables**

- **g1**:
  - When clicked = 0: Flip self. Use `neighbor_table_00_01_10_11` for (0, neighbor) to update unspecified neighbors (e.g., down/right in H02 step 3).
  - When clicked = 1: Flip self. Use `neighbor_table_00_01_10_11` for (1, neighbor) to update unspecified neighbors (e.g., A/G in H02 step 3).

- **g2**:
  - When clicked = 0: Flip self and left neighbor (if exists). Use `neighbor_table_00_01_10_11` for (0, neighbor) to update left neighbor.
  - When clicked = 1: Flip self and right neighbor (if exists). Use `neighbor_table_00_01_10_11` for (1, neighbor) to update right neighbor. Exceptions exist for position-dependent stencils (e.g., H17 step 6 affects F and I).

- **g3**:
  - When clicked = 1: Flip self and right neighbor (if exists). Use `neighbor_table_00_01_10_11` for (1, neighbor) to update right neighbor (e.g., B in H13 step 1). When clicked = 0: Flip self only.

**Neighbor Table Lookup (Universal, with glyph overrides)**
- For all glyphs, neighbor updates depend on (clicked, neighbor) values:
  - (0, 0) → 1
  - (0, 1) → 1
  - (1, 0) → 1
  - (1, 1) → 0
  (Observed in g1: (0, 0)→1; g3: (1, 0)→1; g2: (1, 0)→1 with exceptions).

**State Transition Constraints**
- All updates apply simultaneously using original board values.
- Neighboring cells are clipped at board boundaries.
- Clicked cell's value determines rule application (0 vs 1).
- Position-dependent exceptions exist for g2 (e.g., H17 step 6 affects F and I).
