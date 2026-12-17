

# Reusable Skill for Transition Rules

## Glyph g1
**Rule**: Clicking a g1 cell flips its value. If the cell was 0, it becomes 1; if it was 1, it becomes 0. No neighboring cells are affected.
- **Evidence**: In trajectory H01, clicking E (g1) when it was 1 flipped it to 0. In H02, clicking I (g1) when it was 0 flipped it to 1. These changes occurred without affecting neighbors.
- **Application**: Clicking a g1 cell always flips it, regardless of its initial state.

## Glyph g2
**Rule**: Clicking a g2 cell flips its value. If the cell was 0, it becomes 1; if it was 1, it becomes 0. No neighboring cells are affected.
- **Evidence**: In trajectory H01, clicking G (g2) when it was 1 flipped it to 0. In H02, clicking C (g2) when it was 1 flipped it to 0. In H03, clicking G (g2) when it was 1 flipped it to 0. These changes occurred without affecting neighbors.
- **Application**: Clicking a g2 cell always flips it, regardless of its initial state.

## Glyph g3
**Rule**: Clicking a g3 cell flips its value. If the cell was 0, it becomes 1; if it was 1, it becomes 0. No neighboring cells are affected.
- **Evidence**: In trajectory H03, clicking F (g3) when it was 1 flipped it to 0. In H07, clicking F (g3) when it was 1 flipped it to 0. These changes occurred without affecting neighbors.
- **Application**: Clicking a g3 cell always flips it, regardless of its initial state.

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Flip the clicked cell's value** (0 becomes 1, 1 becomes 0).
3. **Do not alter any neighboring cells**.
4. **Repeat** for each subsequent click, applying the same rule to the clicked cell.

## Unresolved Cases
- **Neighbor Effects**: No evidence in the provided trajectories indicates that clicking a cell affects its neighbors. All observed changes involved only the clicked cell. This suggests that the rules for g1, g2, and g3 are identical, and the glyphs are merely visual indicators. Further data would be needed to confirm if neighbor interactions exist.