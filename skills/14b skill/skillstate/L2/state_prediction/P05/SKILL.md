# One-Step State Transitions

## Action "A"

- When clicked cell is 1, Flip the clicked cell (A) from 1 to 0. All other cells remain unchanged. (evidence: P05-001)
- When clicked cell is 0, Flip the clicked cell (A) from 0 to 1. All other cells remain unchanged. (evidence: P05-014)

The effect is unknown when no single branch applies.

## Action "B"

- When B is clicked, Flip B and E. For each, new value = 1 - original value. All changes apply simultaneously using original values. (evidence: P05-002, P05-003)

The effect is unknown when no single branch applies.

## Action "C"

- When glyph is g2, flip the clicked cell (index 2) and leave all other cells unchanged (evidence: P05-004, P05-017)

The effect is unknown when no single branch applies.

## Action "D"

- When clicked cell is 0 or 1, flip clicked cell (D) and its right neighbor (E) (evidence: P05-006, P05-018, P05-019)

The effect is unknown when no single branch applies.

## Action "E"

- When glyph is g3, flip E and F (evidence: P05-007, P05-008)

The effect is unknown when no single branch applies.

## Action "F"

- When action is F (glyph g1), stencil: [F, I]; clicked_update: flip; neighbor_table: [1, 0, 1, 0]; changes: [{'op': 'changed', 'path': '/colors/5', 'before': '0', 'after': '1'}, {'op': 'changed', 'path': '/colors/8', 'before': '0', 'after': '1'}, {'op': 'changed', 'path': '/colors/5', 'before': '1', 'after': '0'}, {'op': 'changed', 'path': '/colors/8', 'before': '1', 'after': '0'}] (evidence: P05-009, P05-010, P05-022, P05-023)

The effect is unknown when no single branch applies.

## Action "G"

- When clicked cell is 0 or 1, flip the clicked cell's state (0→1 or 1→0), no changes to other cells (evidence: P05-011, P05-024)

The effect is unknown when no single branch applies.

## Action "H"

- When H is 1, H becomes 0 (evidence: P05-012)
- When H is 0, H becomes 1 (evidence: P05-025)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for H toggling depends on its initial value, but the provided transitions do not cover all possible scenarios (e.g., H=0 remaining 0).

## Action "I"

- When clicked cell value is 1, flip clicked cell to 0, no neighbors affected (evidence: P05-013)
- When clicked cell value is 0, flip clicked cell to 1, no neighbors affected (evidence: P05-026)

The effect is unknown when no single branch applies.

### Unresolved

- Need to confirm if the toggle applies universally to all g3 clicks regardless of initial state, as P05-026's transitions include both 0→1 and 1→0 cases while P05-013 only shows 1→0. The rule may be incomplete if there are cases where g3 clicks don't toggle.
