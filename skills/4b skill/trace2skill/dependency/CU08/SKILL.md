---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



### Key Steps
1. Use `inspect` to verify all prerequisites and available_outputs before installing any component
2. Focus exclusively on components in `required_output`; avoid installing unnecessary components like PDF unless mandated
3. Install components in dependency order (e.g., glyph_ready → font_ready → text_ready → screen_ready → print_ready)
4. Re-inspect after each installation to confirm component readiness
5. Stop immediately when all requested outputs are confirmed as ready
6. Reuse `starting_stock` outputs when possible
7. Do not attempt to install components already in `available_outputs`



### Required Installation Order
Install components in this exact sequence: install_runtime → install_glyph → install_font → install_text → install_layout → install_raster → install_print. This order ensures all dependencies are met.

### Validation Steps
1. Inspect available_outputs first
2. Install components in sequence
3. Submit only when print_ready is confirmed


## Workflow

1. **Verify target output first**: Use `inspect` to confirm the exact target output is available or needs installation.
2. **Check prerequisites**: Always verify all required components are available before installing any tool.
3. **Prioritize required components**: Focus on installing components directly related to the target output first.

## Validation Checklist
- [ ] Confirm target output is correctly identified
- [ ] Verify all prerequisites are met
- [ ] Avoid installing unrelated components