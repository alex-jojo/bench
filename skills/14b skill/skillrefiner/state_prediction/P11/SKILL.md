## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

**Glyph-specific rules with state/position checks**:
- **g2**: Always toggles its own value (0↔1) without affecting neighbors, regardless of state or position.
- **g1**: When clicked, toggles its own value. If the cell's value is 0, additional neighbor effects may apply (e.g., below neighbor) but require validation; if 1, different rules may apply. Always verify bounds (e.g., row < 3 for 'below') before applying neighbor effects.
- **g3**: If clicked on a 0, toggles its own value. If clicked on a 1, toggles its own value and right neighbor (if exists). Always check for boundary conditions (e.g., column < 3 for right neighbor).

**Core principles**:
- Check the clicked cell's value (0/1) and position before applying any glyph rule.
- Apply all changes simultaneously using the original board state.
- Clip at board boundaries; do not trigger chained clicks.
- Prioritize validated rules from passing traces (Clusters 0,1,2) while guarding against overgeneralization (Clusters 101,102,100).