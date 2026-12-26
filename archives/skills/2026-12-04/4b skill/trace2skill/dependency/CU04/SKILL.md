---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Key Practices
1. Always use `inspect` before installing any component to verify available_outputs and required prerequisites
2. Install only components directly required for the target output
3. Check prerequisites for each installation and prioritize dependency order (e.g., layout_ready before export_ready)
4. Submit immediately when all requested outputs are confirmed ready via `inspect`

### Dependency Check Protocol
- Verify all dependencies are present before installation
- Avoid installing non-essential components like text_ready or pdf_ready unless mandated
- Use `inspect` after each installation to confirm progress

### Key Workflow
1. Install components in dependency order: Export → Font → Glyph → Layout → PDF → Preview → Print → Raster → Runtime → Screen → Text
2. Use `inspect` after each install to verify available outputs
3. Submit only when all required outputs are confirmed

### Critical Rules
- Never install components without verifying prerequisites
- Avoid redundant installations
- Submit immediately when all requested outputs are ready

### Verification Checklist
1. Confirm all dependencies are installed
2. Verify required outputs are ready
3. Ensure no missing components
