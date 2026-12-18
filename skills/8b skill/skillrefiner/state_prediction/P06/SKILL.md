---
name: p06-next-state
description: Predict the complete state after one action.
---
# Transition Rules

## Glyph-specific Rules

### g3
- **Always flips itself** regardless of its state (0 or 1). No neighbor effects. Supported by H01, H03, H06, H10, H12, H15, H16, H18, H19.

### g2
- **When clicked as 0**: Flips self and left neighbor (if exists). Supported by H03, H10, H16.
- **When clicked as 1**: Flips self only. Supported by H11, H16, H19.

### g1
- **When clicked as 1**: Flips self and right neighbor (if exists). Supported by H03, H07, H10, H11.
- **When clicked as 0**: Flips self only. Supported by H06, H15, H17.

## Neighbor Interaction Rules
- **Clip at boundaries**: No neighbor effects for edge cells. For example, clicking A (leftmost) affects only self and right neighbor (if exists).
- **Simultaneous updates**: All changes are applied based on the pre-action state. No chained clicks.

## Key Observations
- **g3**: Confirmed self-flip in all traces (H01, H03, H06, H10, H12, H15, H16, H18, H19).
- **g2**: Conflicting evidence for 0-click behavior (H10 vs. H16), but H16 and H19 confirm self-only flip for 1-click.
- **g1**: Mixed results for 0-click (H15 vs. H03), but H06 and H17 support self-only flip for 0-click.

## Unresolved Cases
- **g2 0-click**: H10 shows flipping left and right neighbors, conflicting with H16's left-only flip. Position-dependent behavior remains uncertain.
- **g1 0-click**: H15 contradicts H03's right-neighbor flip, suggesting context-dependent rules.
