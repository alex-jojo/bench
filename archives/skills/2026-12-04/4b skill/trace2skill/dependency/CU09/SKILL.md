---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Steps
1. Always verify prerequisites using `inspect` before installing any component
2. Leverage preinstalled components (e.g., `runtime_ready`) to reduce installations
3. Prioritize the required output (`export_ready`) first to avoid redundant steps
4. Check if required output is already available in starting_stock before installing anything
5. Install only components explicitly listed in required_output
6. Use `inspect` to confirm available outputs and dependencies before installation
7. Submit only when all requested outputs are confirmed as ready
8. Install components in sequence: Font → Glyph → Layout → Text before PDF
9. Verify each installed component's availability in available_outputs after installation
10. Avoid installing components that are already ready (voids the image)

### Installation Sequence
Install components in this order: export_ready → font_ready → glyph_ready → layout_ready → pdf_ready → preview_ready → print_ready → raster_ready → runtime_ready → screen_ready → text_ready

### Validation Checks
- Do not install components not explicitly listed in required_output
- Always verify prerequisites using `inspect` before installation
- Confirm all prerequisites are met before installation
- Do not install after submission is complete

### Progress Tracking
After each installation, inspect available_outputs to verify progress and avoid redundant steps. Use `inspect` to confirm output readiness before proceeding.

### Submission Criteria
Submit only when all required outputs are confirmed in available_outputs. Avoid submission until "print_ready" is achieved.
