

## Core Transition Protocol
1. **Pre-Click Validation**: Always check the target cell's current value (0/1) before applying any glyph-specific rule.
2. **Original State Compliance**: When applying multiple changes, use the original board state from before any clicks in the current step, not intermediate updates.
3. **Simultaneous Application**: Treat all clicks in a step as simultaneous - do not chain effects or assume state changes from earlier clicks in the same step.
4. **Value-Specific Rules**: For glyphs with multiple rules (e.g., g1), apply the rule variant that matches the target cell's value (0/1) at the moment of clicking.

## Glyph Transition Rules

Always check the cell's value (0/1) before applying glyph rules:
- **g1**: Clicking a 0 toggles adjacent cells diagonally; clicking a 1 inverts the cell itself.
- **g2**: Clicking a 0 flips the cell and its right neighbor; clicking a 1 flips the cell and its left neighbor.
- **g3**: Clicking a 0 toggles the cell and its vertical neighbors; clicking a 1 toggles the cell and its horizontal neighbors.

Apply changes simultaneously using the original board state, not intermediate updates.

## State Analysis
- Compare current colors with goal colors to identify required transitions
- Note that clicking a 0 may have different effects than clicking a 1 for same glyph
- Use systematic patterns rather than random clicking to achieve target configurations

## Execution Rules
- Never assume chained click effects - each click operates on original board state
- Track remaining clicks carefully to ensure goal state is reachable within budget
- Verify final state matches goal after last click
