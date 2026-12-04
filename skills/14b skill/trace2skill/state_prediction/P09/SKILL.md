# Complete skill directory

## File SKILL.md

---
name: p09-next-state
description: Predict the complete state after one action.
---

## Transition rules

### Testing Requirements
- **g1**: Verify position-dependent rules (e.g., right-neighbor toggling only applies when a right neighbor exists; below-neighbor toggling only applies when a below neighbor exists). Confirm both 0/1 behaviors.
- **g2**: Test column/row-specific toggles (e.g., column 3 toggles left, row 2/3 toggles above). Confirm 0/1 behaviors.
- **g3**: Verify 0-state behavior separately from 1-state. Document observed variations (e.g., no transitions in success records for 1-state).

### State-Dependent Validation
1. Always check if the clicked cell is 0 or 1 before applying rules.
2. For 0-state clicks: Verify neighbor toggling (e.g., g1's right-neighbor, g2's right-neighbor).
3. For 1-state clicks: Confirm self-toggle behavior (e.g., g3's confirmed 1-state rule) or unresolved behaviors (e.g., g1's right/down toggle).
4. Boundary cells (e.g., column 3, row 1) may have different neighbor rules - explicitly test these.

### Implementation Notes
- All changes use the original board state before the click.
- Neighbor toggles are clipped at boundaries; out-of-bounds cells remain unchanged.
- Changes are applied simultaneously; chained clicks are disabled.

## Transition rules

### Glyph-Specific Toggle Rules
- **g1**: When clicked:
  - If the cell is **0**: Toggles self and its **right neighbor** (if exists). Example: Clicking E (column 2) toggles E and F; clicking I (column 3) toggles only I.
  - If the cell is **1**: Toggles self, its **right neighbor** (if exists), and the **cell directly below** (if exists). Example: Clicking D (row 2, column 1) toggles D, E, and G. **Note**: Conflicting evidence exists (e.g., Patch 4 reports no change on 1-state; this rule reflects observed toggling in Patch 1/3).

- **g2**: When clicked:
  - If the cell is **0**: Toggles self and its **right neighbor** (if exists). Example: Clicking F (column 3) toggles F and E.
  - If the cell is **1**: Toggles self, its **left neighbor** (if exists), and the **cell directly above** (if exists). Example: Clicking B (row 1, column 2) toggles B and A; clicking F (row 2, column 3) toggles F, E, and C. **Note**: Boundary clipping applies (e.g., column 3 has no right neighbor, row 1 has no above neighbor).

- **g3**: When clicked:
  - If the cell is **0**: Toggles self only. Example: Clicking B (row 1, column 2) toggles B.
  - If the cell is **1**: Toggles self only (observed in success records) **or** toggles self and left neighbor (unconfirmed; no observed transitions in success records). Example: Clicking H (row 3, column 2) toggles H alone. **Note**: 0-state behavior is confirmed, 1-state behavior is unresolved.

### Boundary Handling
All changes are applied simultaneously using the original board state. Neighboring cells outside the board boundaries are ignored. Always verify coordinates against board dimensions before applying transitions.

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

# Transition Rule Evidence
**g1**: Observed in steps 1/5 (right neighbor on 0, right/down on 1). **g2**: Row 2 F click confirmed left neighbor on 1. **g3**: B vs H clicks showed consistent self-toggle only. **Conflicts**: Patch 4 reports g1 1-state does nothing; this rule reflects observed toggling in Patch 1/3.

