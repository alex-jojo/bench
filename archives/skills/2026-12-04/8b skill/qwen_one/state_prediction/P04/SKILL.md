

# Reusable Skill for Board Transitions

## Glyph Transition Rules

### g1 (Buttons: D, G)
- **Rule**: Clicking a g1 cell toggles itself and the cell **below** if the cell is **0**, or toggles itself and the cell **above** if the cell is **1**.
- **Evidence**:
  - **H03**: Clicking E (g3) toggles itself only (implying g1 may have a simpler rule).
  - **H07**: Clicking D (g1) toggles itself and the cell below (G) when it was 0.
  - **H17**: Clicking D (g1) toggles itself and the cell below (G) when it was 0.
- **Unresolved**: Conflicting evidence for g1's behavior when the cell is 1.

### g2 (Buttons: B, H)
- **Rule**: Clicking a g2 cell **always** toggles itself and the cell **to the right**.
- **Evidence**:
  - **H01**: Clicking H (g2) toggles H and I.
  - **H02**: Clicking H (g2) toggles H and I.
  - **H04**: Clicking B (g2) toggles B and C.
- **Unresolved**: No counterexamples identified.

### g3 (Buttons: A, C, E, I)
- **Rule**: Clicking a g3 cell toggles itself and the cell **to the left** if the cell is **0**, or toggles itself and the cell **to the right** if the cell is **1**.
- **Evidence**:
  - **H03**: Clicking E (g3) toggles itself (implying g3 may have a simpler rule).
  - **H15**: Clicking G (g1) toggles itself (confusing, but g3 is not involved).
- **Unresolved**: Limited examples and conflicting evidence for g3's behavior.

---

## Application Procedure

1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check Cell State**: Note the value (0 or 1) of the clicked cell before the click.
3. **Apply Rule**:
   - **g1**: Toggle itself and the cell below (if 0) or above (if 1).
   - **g2**: Toggle itself and the cell to the right.
   - **g3**: Toggle itself and the cell to the left (if 0) or to the right (if 1).
4. **Boundary Handling**: If the cell is at the edge, the adjacent cell is ignored (e.g., no cell to the left of A).

---

## Uncertainties

- **g1** and **g3** rules are not fully validated due to limited examples and conflicting evidence.
- **g3** behavior requires more data to confirm its toggle direction based on cell state.