## Transition rules

For g2: Clicking toggles the cell itself regardless of its pre-click value (0/1), with no neighbor effects.

For g3: If the clicked cell was 1, toggle the cell and its right neighbor (if in bounds). If the clicked cell was 0, toggle only the cell (no neighbor effects).

For g1: If the clicked cell was 0, toggle the cell and the cell directly below (if in bounds). If the clicked cell was 1, toggle only the cell (no neighbor effects).