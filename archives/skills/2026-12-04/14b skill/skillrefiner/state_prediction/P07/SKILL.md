## Transition rules

**Glyph-specific rules with state-dependent behavior and boundary checks:**
- **g1**: Clicking a 1 toggles the cell and its right neighbor (if within bounds). Clicking a 0 toggles only the cell.
- **g2**: Always toggles the cell itself regardless of state. No neighbor toggling observed in validated traces.
- **g3**: Clicking a 0 toggles the cell and its left neighbor (if within bounds). Clicking a 1 has no defined behavior (unobserved in training data).

**Universal rules:**
- All toggles use the original board state before the click.
- Neighbor toggles are clipped at grid boundaries.
- No chained clicks or state-dependent neighbor toggles unless explicitly defined.

**Guardrails:**
- Avoid inferring rules for unobserved glyph-state combinations (e.g., g3 on 1s).
- Verify neighbor existence before applying toggles.
- Treat g2 and g3 rules as strictly state-dependent, not uniform across all values.