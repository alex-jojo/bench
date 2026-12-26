

**Glyph Transition Rules**

- **g1**:
  - Clicked=0: Flip self and down neighbor (e.g., B=0→1, E=0→1).
  - Clicked=1: Flip self only (e.g., B=1→0).

- **g2**:
  - Clicked=0: Flip self only (e.g., C=0→1).
  - Clicked=1: Flip self and right neighbor (e.g., D=1→0, E=0→1).

- **g3**:
  - Clicked=0: Flip self only (e.g., F=0→1).
  - Clicked=1: Flip self and right neighbor (e.g., A=1→0, B=0→1).

**Neighbor Table for g2 (clicked=1):**
- (1, 0) → 1
- (1, 1) → 0
