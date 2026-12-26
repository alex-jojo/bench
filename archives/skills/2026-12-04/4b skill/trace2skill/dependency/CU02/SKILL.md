---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Workflow
1. Inspect available_outputs to identify missing components and verify prerequisites
2. Install components in dependency order: runtime_ready → glyph_ready → font_ready → layout_ready → pdf_ready → preview_ready → print_ready → raster_ready → screen_ready → text_ready
3. Verify output availability after each installation using `inspect`
4. Submit only when all requested outputs (e.g., text_ready, print_ready) are explicitly confirmed in available_outputs

### Validation Checks
- Never install components without prerequisite outputs
- Reuse supplied and completed outputs
- Confirm each installation produces the expected output (e.g., `font_ready`)
- Avoid reinstalling components already marked as ready in available_outputs

### Inspection Protocols
- Always check prerequisites with `inspect` before installation
- Verify required output completion (e.g., `print_ready`) before proceeding
- Regularly inspect available_outputs to track progress and avoid redundant installations


## Dependency Order

Install components in sequence that respects dependencies: runtime_ready → glyph_ready → font_ready → layout_ready → pdf_ready → preview_ready → print_ready → raster_ready → screen_ready → text_ready