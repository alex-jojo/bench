---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Workflow
1. Use `inspect` to verify available_outputs and prerequisites before installation
2. Follow dependency order: runtime → glyph → font → text → layout → pdf → preview → print → raster → screen → export
3. Install only components required for the target output (e.g., `export_ready`)
4. Confirm each installation with `inspect` after deployment
5. Submit only when all requested outputs are confirmed ready

### Critical Checks
- Match `available_outputs` with starting_stock
- Install prerequisites before dependent components
- Avoid submitting until `inspect` verifies all required outputs

### Do Not
- Skip post-installation inspections
- Install components out of required order
- Submit before all requested outputs are ready
