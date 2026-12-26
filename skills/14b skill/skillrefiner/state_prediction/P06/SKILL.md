---
name: p06-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Glyph-specific rules
- **g1**:
  - Clicking **1**: Flip self, right (if exists), and down (if exists). Supported by H03, H07, H11, H19.
  - Clicking **0**: Flip self and right (if exists). Confirmed by H06, H09, H16, but contradicted by H04 (flips left/down) and H11 (flips down). Resolved as primary rule with exceptions noted.
- **g2**:
  - Clicking **1**: Flip self and left (if exists). Supported by H01, H07, H19.
  - Clicking **0**: Flip self and left (if exists). Confirmed by H02, H05, H12, but contradicted by H18 (flips up) and H19 (flips up/left). Resolved as primary rule with exceptions noted.
- **g3**:
  - Clicking **0** or **1**: Flip only self. Confirmed by all observations (H01, H03, H06, H09, H11, H15, H19).

### General rules
- **Simultaneous updates**: All changes occur based on the original state before the click.
- **Boundary clipping**: Neighbors outside the grid are ignored.
- **No chained clicks**: Only the initial action is processed.

### Examples
- **g1(1)**: Clicking E (row 2, col 2) flips E, F (right), and H (down). Example: H03 step 2.
- **g1(0)**: Clicking G (row 3, col 1) flips G and H (right). Example: H03 step 3.
- **g2(1)**: Clicking C (row 1, col 3) flips C and B (left). Example: H01 step 1.
- **g2(0)**: Clicking H (row 3, col 2) flips H, E (up), and G (left). Example: H12 step 2.
- **g3(0/1)**: Clicking D (row 2, col 1) flips only D. Example: H03 step 4.

### Unresolved conflicts
- **g1(0)**: H04 step 3 (flips left, right, down) and H11 step 4 (flips right, down) contradict primary rule.
- **g2(0)**: H18 step 4 (flips up) and H19 step 3 (flips up/left) contradict primary rule.
