---
name: state-prediction-p06-h03
description: |
  Skill for Instance P06 with reused cell flipping logic
---

# Skill for Instance P06

## Glyph Transition Rules

### g1 (Buttons: E, G, I)
- **When clicked is 1**:
  - [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: clicked is 1 and glyph is g1 | provides: flip with down/right neighbors]
- **When clicked is 0**:
  - [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: clicked is 0 and glyph is g1 | provides: flip with up/right neighbors]

### g2 (Buttons: A, C, H)
- **When clicked is 1**:
  - [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: clicked is 1 and glyph is g2 | provides: flip with up/left/right neighbors]
- **When clicked is 0**:
  - [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: clicked is 0 and glyph is g2 | provides: flip only]

### g3 (Buttons: B, D, F)
- **When clicked is 1**:
  - [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: clicked is 1 and glyph is g3 | provides: flip only]
- **When clicked is 0**:
  - [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: clicked is 0 and glyph is g3 | provides: flip only]

---

## Application Procedure

1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).
2. **Check Original Value**: Note the original state (0 or 1) of the clicked cell.
3. **Apply Rule**:
   - For **g1**: Use the shared flipping logic with appropriate neighbor interactions based on clicked value.
   - For **g2**: Use the shared flipping logic with appropriate neighbor interactions based on clicked value.
   - For **g3**: Use the shared flipping logic with no neighbor interactions.

---

## Supporting Evidence

- **g1 Rule for 1**: Confirmed by clicking E (step 2) and G (step 3).
- **g1 Rule for 0**: Confirmed by clicking G (step 3).
- **g2 Rule for 1**: Confirmed by clicking H (step 4).
- **g3 Rules**: Confirmed by clicking B (step 1) and F (step 5).

**Unresolved Case**: The rule for g2 when clicked is 0 has not been tested. It is inferred to match g3's behavior (no neighbor effects) but requires further validation.
