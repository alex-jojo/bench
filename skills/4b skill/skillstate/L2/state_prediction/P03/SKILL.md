# One-Step State Transitions

## Action "A"

- When button A has glyph g2, Flip the value of button A (0→1 or 1→0) regardless of its original state. No other cells are modified. (evidence: P03-001, P03-015)

The effect is unknown when no single branch applies.

## Action "B"

- When glyph is 'g1' and clicked cell value is 1, clicked cell flips to 0. Right neighbor (C) and down neighbor (D) are updated based on neighbor_table: (1,0)→1, (1,1)→0. (evidence: P03-003, P03-005)
- When glyph is 'g1' and clicked cell value is 0, clicked cell flips to 1. No neighbors are affected. (evidence: P03-017)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between P03-002 and P03-003 regarding neighbor updates when clicked cell is 1.
- Inconsistent neighbor updates in P03-006 for down neighbor (D) when clicked cell is 1.

## Action "C"

- When clicked_value == 1, flip C and B to 0 (evidence: P03-004)
- When clicked_value == 0, flip C to 1 and B to 1 (evidence: P03-016, P03-020)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions for 'C' when clicked_value is 0: some examples show B is flipped to 1, others show B remains unchanged. This inconsistency suggests the rule may depend on B's initial state, which is not captured in the derived rule.

## Action "D"

- When the clicked cell is 1, the cell's value becomes 0 (evidence: P03-009)
- When the clicked cell is 0, the third column (C, F, I) is flipped (evidence: P03-021)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between P03-009 and P03-021: P03-009 describes a general 'g3' cell flip when value is 1, while P03-021 specifies a 'D' action with third-column flip based on clicked cell value. These rules are mutually exclusive for the same action (D) and glyph (g3). The observed transitions in P03-021 contradict P03-009's general rule when applied to 'D'.

## Action "E"

- When action is 'E' and glyph is 'g3', state (evidence: P03-010, P03-022)

The effect is unknown when no single branch applies.

## Action "F"

- When glyph is 'g2', flip the clicked cell (F) and update its up and left neighbors based on the neighbor_table [0,1,1,0]. (evidence: P03-018, P03-007, P03-008, P03-019)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between P03-023 (universal flip) and other buckets (conditional flip). The recorded transitions in P03-023 indicate the cell is always flipped, but other buckets require the cell to be 1. However, the problem states that recorded results take precedence, so the universal flip rule is adopted.

## Action "G"

- When clicked_cell_glyph is 'g3', clicked_update = 1 - clicked_value; all other cells remain unchanged (evidence: P03-024)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules (P03-011 and P03-024) both describe 'g3' glyph behavior but differ in conditions. The training data shows that clicking G toggles its value regardless of initial state (evidenced by transitions in P03-024). P03-011's condition (value 1 → 0) is a subset of the general toggle rule. The correct rule is the toggle behavior (P03-024), as it explains all observed transitions including 0→1 cases.

## Action "H"

- When cell_value == 1 and left_neighbor == 0, set cell to 0, set left_neighbor to 0 (evidence: P03-012)
- When cell_value == 1, flip cell, toggle right_neighbor (evidence: P03-013)
- When cell_value == 0, flip cell to 1 (evidence: P03-025)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between P03-013 and P03-025 for cell_value == 1: P03-013 states cell is flipped and right_neighbor is toggled, while P03-025 claims no changes if cell is 1. Training transitions in P03-013 confirm cell is flipped and right_neighbor is toggled when cell is 1, resolving the conflict in favor of P03-013.

## Action "I"

- When action is 'I' and glyph is 'g1', Flip the clicked cell (I) from 1 to 0, and leave all other cells unchanged. (evidence: P03-014, P03-026)

The effect is unknown when no single branch applies.
