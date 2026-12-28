---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component Upgrade Skill

## Rules
- Install **runtime_ready** first as a prerequisite for all sequential components (glyph, font, text, layout, pdf, export).
- For **export_ready**, install components in strict sequence: runtime → glyph → font → text → layout → pdf → export.
- **preview_ready** requires **layout_ready** as a prerequisite.
- **print_ready** requires an unlisted prerequisite not tracked in available_outputs.
- Install only components directly required for the target output; unrelated installations void the image.
- Submit when all requested outputs are ready in available_outputs.

## Key Observations
- Trace CU04-R01 confirms export_ready requires full sequence of prior components.
- Trace CU04-R12 shows preview_ready fails without layout_ready.
- Trace CU04-R14 indicates print_ready fails despite layout_ready and preview_ready being present.
- Trace CU04-R05 confirms runtime is prerequisite for glyph_ready.
- Trace CU04-R17 validates runtime and glyph are required for screen_ready.

## Conflicts Resolved
- CU04-R05: runtime is prerequisite for glyph_ready, even if not explicitly stated.
- CU04-R14: print_ready depends on untracked prerequisite, not layout_ready.
- CU04-R12: preview_ready requires layout_ready, not runtime.
