

### Skill for Instance P10

#### Glyph g1 (buttons B, D, H)
**Rule**: When a cell with glyph g1 is clicked:
- **If the cell is 0**: Flip it to 1. Additionally, if the **right neighbor exists and is 0**, flip the right neighbor to 1.
- **If the cell is 1**: Flip it to 0. No neighbors are affected.

**Evidence**:
- **H03**: Clicking H (g1, value 0) flipped H and right neighbor I (0→1).
- **H02**: Clicking B (g1, value 0) flipped B (0→1), but right neighbor C (1) remained unchanged.
- **H06**: Clicking B (g1, value 0) flipped B (0→1), right neighbor C (1) unchanged.
- **H04**: Clicking A (g1, value 1) flipped A (1→0), no neighbors changed.

#### Glyph g2 (buttons E, F, G)
**Rule**: When a cell with glyph g2 is clicked:
- Flip the cell to 1 if it was 0, or 0 if it was 1. **No neighbors are affected**.

**Evidence**:
- **H01**: Clicking E (g2, value 1) flipped E (1→0), no neighbors changed.
- **H02**: Clicking E (g2, value 1) flipped E (1→0), no neighbors changed.
- **H06**: Clicking F (g2, value 1) flipped F (1→0), no neighbors changed.
- **H05**: Clicking E (g2, value 1) flipped E (1→0), no neighbors changed.

#### Glyph g3 (buttons A, C, I)
**Rule**: When a cell with glyph g3 is clicked:
- Flip the cell to 1 if it was 0, or 0 if it was 1. **No neighbors are affected**.

**Evidence**:
- **H01**: Clicking I (g3, value 1) flipped I (1→0), no neighbors changed.
- **H01**: Clicking I (g3, value 0) flipped I (0→1), no neighbors changed.
- **H03**: Clicking C (g3, value 0) flipped C (0→1), no neighbors changed.
- **H13**: Clicking I (g3, value 1) flipped I (1→0), no neighbors changed.

#### Application Procedure
1. **Identify the clicked cell's glyph** (g1, g2, or g3).
2. **Check the cell's original value** (0 or 1).
3. **Apply the corresponding rule**:
   - For **g1**: Flip the cell. If the cell was 0, also flip the **right neighbor** (if it exists) if it was 0.
   - For **g2/g3**: Flip the cell only; no neighbor changes.
4. **Update all affected cells simultaneously** based on the original board state.

**Unresolved Cases**: 
- The g1 rule's conditional neighbor flip is supported by H03 but not fully tested in all edge cases (e.g., left/right boundaries). Further evidence is needed to confirm if other neighbors (e.g., down) are ever affected.