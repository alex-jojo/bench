# One-Step State Transitions

## Action "A"

- When clicked_cell_value == 1, flip clicked_cell and right_neighbor (evidence: P11-001, P11-014)
- When clicked_cell_value == 0, flip clicked_cell only (evidence: P11-014, P11-015)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions in P11-001 show flipping both A and B when B is 0, contradicting the rule that flips only A when B is 0.
- P11-002's transition where only A is flipped when B is 0 aligns with the rule but conflicts with P11-001.

## Action "B"

- When clicked_cell_value == 0, clicked_update = 1, other cells unchanged (evidence: P11-016)
- When clicked_cell_value == 1, clicked_update = 0, other cells unchanged (evidence: P11-016)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims about neighbor effects (e.g., P11-003) are set aside. The universal flip rule (P11-016) explains all transitions where B's value is toggled regardless of initial state. No evidence supports neighbor changes for this action.

## Action "C"

- When button C is clicked, flip the value of C and leave all other cells unchanged (evidence: P11-017)

The effect is unknown when no single branch applies.

## Action "D"

- When button D is clicked, flip the value of D, leave all other cells unchanged (evidence: P11-006, P11-018)

The effect is unknown when no single branch applies.

## Action "E"

- When button 'E' is clicked, flip the value of 'E' and leave all other cells unchanged (evidence: P11-007, P11-019)

The effect is unknown when no single branch applies.

## Action "F"

- When button F is clicked, flip the clicked cell (F) and the cell directly below it (I). (evidence: P11-008, P11-020)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions in P11-009 and P11-021 suggest uncertainty about whether I is affected when F is clicked. However, the skill descriptions of P11-008 and P11-020 indicate that flipping both F and I is consistent with all observed outcomes, including cases where F=0 or F=1.

## Action "G"

- When action == 'G', flip the state of G (position 6) and leave all other cells unchanged (evidence: P11-010, P11-022)

The effect is unknown when no single branch applies.

## Action "H"

- When clicked_cell_value == 1, clicked_update = 0; right_neighbor_update = 1 (evidence: P11-011, P11-012)
- When clicked_cell_value == 0, clicked_update = 1; right_neighbor_update = 0 (evidence: P11-023)
- When clicked_cell_value == 0 and right_neighbor_value == 0, clicked_update = 1; right_neighbor_update = 0 (evidence: P11-024)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions for H=0 and I=1: some cases toggle I, others do not.

## Action "I"

- When clicked_cell_value == 0, clicked_update = 1; other cells unchanged (evidence: P11-013, P11-025)
- When clicked_cell_value == 1, clicked_update = 0; other cells unchanged (evidence: P11-013, P11-025)

The effect is unknown when no single branch applies.
