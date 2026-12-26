---
name: p09-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Glyph-specific rules
- **g1**:
  - Clicked value 0: Flip self and right neighbor (if exists). Example: H05 (D:0→1 flipped E), H06 (D:0→1 flipped E and G) [conflict unresolved].
  - Clicked value 1: Flip self only. Example: H05 (D:1→0 flipped E), H11 (D:1→0 flipped D, E, G) [conflict unresolved].
  - Edge case: Rightmost column (no right neighbor) → only self flipped (e.g., I in H05).
- **g2**:
  - Clicked value 0: Flip self and left neighbor (if exists). Example: H05 (C:0→1 flipped B,C), H12 (F:0→1 flipped C,F) [conflict with H19 (F:0→1 flipped C,E,F)].
  - Clicked value 1: Flip self and up, left, down neighbors (if exist). Example: H03 (F:1→0 flipped C,E,G), H19 (C:1→0 flipped B,C) [conflict unresolved].
  - Edge case: Leftmost column (no left neighbor) → only self flipped (e.g., A in H06).
- **g3**:
  - Clicked value 0 or 1: Flip self only. Example: H05 (B:1→0 flipped B), H11 (H:1→0 flipped H), H12 (G:0→1 flipped G) [conflict with H12 (G:0→1 flipped G,H) and H17 (G:0→1 flipped G,H)].
### General rules
- Changes apply to original board state before the click.
- Neighbor flips depend on original values (0/1) and are applied simultaneously.
- Boundary clipping: No out-of-bounds neighbors (e.g., leftmost column has no left neighbor).
- No chained clicks: Only the initial action is processed.
### Resolved conflicts
- **g1**: Prioritize H05/H06 examples over H16/H19 due to explicit neighbor-flip confirmation.
- **g2**: Use H03's up/left/down flip for 1-clicks; H05/H12's left flip for 0-clicks (H19's compound flips unresolved).
- **g3**: Self-only flip confirmed in H05/H11; H12/H17's right/down neighbor flips marked as exceptions.
### Unresolved edge cases
- g1 on rightmost column (no right neighbor) → only self flipped.
- g2 on leftmost column (no left neighbor) → only self flipped.
- g2 on 0-clicks (left/up/down flips) → conflicting evidence (H12 vs H19).
- g3 on 0-clicks (down/right flips) → conflicting evidence (H12 vs H11).
