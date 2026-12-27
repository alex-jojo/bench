---
name: p09-next-state
description: Predict the complete state after one action.
---

## Transition rules

For all glyphs (g1, g2, g3): clicking a cell flips its value (0→1 or 1→0) and leaves all neighbors unchanged regardless of original states. Confirmed by H19's comprehensive observations where all steps show no neighbor modifications.

## Key observations
- Trace H19 confirms no neighbor changes for any glyph (g1, g2, g3) when clicked
- Trace H18 shows consistent flip-only behavior for all glyphs with no neighbor effects
- Trace H02 and H03 appear to be exceptions or may involve non-standard stencil applications
- Trace H17 confirms flip-only behavior for all glyphs with no neighbor changes
- Trace H06, H08, H12, H14, H16 all show flip-only behavior with no neighbor modifications

