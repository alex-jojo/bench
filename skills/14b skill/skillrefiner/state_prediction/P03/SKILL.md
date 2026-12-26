---
name: p03-next-state
description: Predict the complete state after one action.
---
## Transition rules
### General Rules
1. **Self-toggle always applies**: Clicking any cell toggles its value (0↔1) regardless of glyph. This is confirmed by all positive clusters (H01, H03, H05, H12, H13, H19) where only the clicked cell changed.
2. **Neighbor effects depend on glyph and clicked value**:
   - **g1**:
     - When clicked as 1: Flips self, right neighbor (if in bounds), and down neighbor (if in bounds). Supported by H04 (B→C,E), H17 (B→C,E), H20 (B→C,E and H→I). Exception: H09 step 1 (H→I only) and H10 step 5 (no down neighbor).
     - When clicked as 0: Only self flips. Supported by H02, H08, H11.
   - **g2**:
     - When clicked as 1: Flips self, left neighbor (if in bounds), and up neighbor (if in bounds). Supported by H14 (F→E,C), H17 (C→B,E). Exception: H10 step 2 (C→B,H) may involve boundary clipping.
     - When clicked as 0: Only self flips. Supported by H02, H08, H11.
   - **g3**:
     - When clicked as 1: Flips self and down neighbor (if in bounds). Supported by H07 step 6 (D→G). Exception: H19 (E→ only) and H02 (D→ only) suggest position-dependent exceptions.
     - When clicked as 0: Only self flips. Supported by H02, H08, H11.
3. **Boundary clipping**: Neighbor effects are clipped at board edges (e.g., no right neighbor for column 3, no down neighbor for row 3). Confirmed in H09 step 1 (H→I only) and H10 step 5 (no down neighbor).
4. **No chained clicks**: All changes apply simultaneously using the original board state. Confirmed by all observations.

### Unresolved Conflicts
- **g1 down neighbor**: H07 step 5 (E→ only) contradicts H04/H17 (E→ down). Likely position-dependent (e.g., E is in row 2, but down neighbor H may be excluded if no effect observed).
- **g3 down neighbor**: H07 step 6 (D→G) contradicts H19 (E→ only). May depend on initial state or unobserved conditions.
- **g2 left/up neighbors**: H10 step 2 (C→B,H) suggests additional neighbors beyond left/up, but no clear pattern.

### Example Effects
- **Clicking B (g1,1)**: Flip B, C (right), and E (down). If B is in column 2, row 1, E is row 2, column 2.
- **Clicking F (g2,1)**: Flip F, E (up), and C (left). If F is column 3, row 2, up is E (row 1, column 3?), left is E (row 2, column 2?) – need to clarify grid layout.
- **Clicking D (g3,1)**: Flip D and G (down). If D is row 2, column 1, G is row 3, column 1.

### Verification
- All rules must be checked against the original state_order (ABCDEFGHI) and grid layout.
- Conflicts are noted and require further data (e.g., H02, H10, H19).