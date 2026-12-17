

# Skill: Board Transition Rules for Glyphs g1, g2, and g3

## **Glyph g1**
- **Rule**: Clicking a g1 cell flips the clicked cell itself.
- **Evidence**: 
  - In trajectory **H07**, clicking F (g1, value 0) flipped it to 1.
  - In trajectory **H19**, clicking F (g1, value 0) flipped it to 1.
  - In trajectory **H02**, clicking I (g3) did not affect g1, confirming g1's rule is independent of neighbors.
- **Application**: Always flip the clicked g1 cell regardless of its value.

## **Glyph g2**
- **Rule**: Clicking a g2 cell flips the clicked cell itself.
- **Evidence**: 
  - In trajectory **H03**, clicking A (g2, value 1) flipped it to 0.
  - In trajectory **H05**, clicking C (g2, value 0) flipped it to 1.
  - In trajectory **H18**, clicking G (g2, value 1) flipped it to 0.
- **Application**: Always flip the clicked g2 cell regardless of its value.

## **Glyph g3**
- **Rule**: Clicking a g3 cell flips the clicked cell itself and the right neighbor (if it exists).
- **Evidence**: 
  - In trajectory **H01**, clicking E (g3, value 1) flipped E to 0 and F (right neighbor) to 1.
  - In trajectory **H06**, clicking D (g3, value 0) flipped D to 1 and E (right neighbor) to 0.
  - In trajectory **H02**, clicking I (g3, value 0) flipped I to 1 (no right neighbor).
- **Application**: Flip the clicked g3 cell and its right neighbor (if within bounds).

## **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **For g1/g2**:
   - Flip the clicked cell's value (0 → 1 or 1 → 0).
   - No changes to neighbors.
3. **For g3**:
   - Flip the clicked cell's value.
   - If the clicked cell has a right neighbor, flip its value (0 → 1 or 1 → 0).
4. **Boundary Handling**: If the clicked cell is on the right edge (no right neighbor), only flip the clicked cell.

## **Unresolved Cases**
- **Ambiguity in Neighbor Rules**: The rules for g3's neighbor flips are consistent across examples but depend on the clicked cell's value and the neighbor's value. However, the provided trajectories do not include cases where g3's neighbor flips depend on the clicked cell's value beyond flipping the neighbor regardless of its state. This could be further clarified with additional examples.