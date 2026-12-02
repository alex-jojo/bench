## Transition rules

Clicking any cell toggles its own value (0↔1) as the primary effect, regardless of glyph or initial state. For neighbor effects:
- **g1**: When clicked as 1, toggles self and cell directly below (if in bounds)
- **g2**: Only toggles self
- **g3**: Toggles self if clicked as 0; toggles self and right neighbor if clicked as 1

**Guardrails**: Verify both 0→1 and 1→0 transitions for each glyph using multiple examples. Neighbor effects must be explicitly validated for each glyph-state combination before application.