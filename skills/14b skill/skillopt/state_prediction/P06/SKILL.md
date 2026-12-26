

**Glyph Transition Rules**

- **g1**:
  - **Clicked = 0**: Keep self (0). Set right neighbor to 0 if original value was 0 (example: H14 step 2).
  - **Clicked = 1**: Flip self (1→0). Flip right neighbor (1→0) using original value (example: H02 step 2).

- **g2**:
  - **Clicked = 0**: Flip self (0→1). Flip left neighbor (0→1) using original value (example: H02 step 1).
  - **Clicked = 1**: Flip self (1→0). No neighbor changes (example: H05 step 1).

- **g3**:
  - **Clicked = 0**: No changes to cell or neighbors (example: H05 step 5).
  - **Clicked = 1**: Flip self (1→0). Flip right (1→0) and down (1→0) neighbors using original values (example: H02 step 4).

All changes apply simultaneously using original board state values. Neighbors are clipped at grid boundaries.
