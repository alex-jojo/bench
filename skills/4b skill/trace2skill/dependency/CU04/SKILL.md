---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Key Workflow Rules
1. Always verify prerequisites with `inspect` before installing any component
2. Reuse existing `available_outputs` to minimize installations
3. Skip installing components already marked as `ready` in `available_outputs`
4. Use `inspect` after each installation to validate progress
5. Submit only when all required outputs are confirmed ready


### Installation Sequence
Follow this proven order: install_runtime → install_glyph → install_font → install_text → install_layout → install_pdf → install_export. Verify `starting_stock` and `available_outputs` before each step. Do not install components out of order; failure to follow this sequence voids the image.


### Critical Checks
- Confirm prerequisites are present in `available_outputs` before installation
- Validate work unit counts before each installation attempt
- Avoid reinstalling components already in `available_outputs`
- Submit only when all requested outputs (e.g., export_ready) are explicitly confirmed


### Common Pitfalls
- Installing unnecessary components (e.g., PDF, glyph, text) that are not required
- Failing to check prerequisites before installation, leading to errors
- Overusing work units by installing redundant components
