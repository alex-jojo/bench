---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always use `inspect` before installing any component to verify prerequisites and check available_outputs.

### Dependency Ordering
Install components in the sequence: Runtime → Glyph → Font → Text → Raster → Print. Verify prerequisites (e.g., `font_ready` before `layout_ready`) before proceeding.

### Output Verification
Inspect `available_outputs` before each installation to confirm prerequisites. Check outputs after each install to avoid redundant steps.

### Required Components
- Only install components explicitly listed in the required_output
- Do not install components not in the required_output

### Prerequisite Checks
- Always verify all prerequisites are met before installation
- Use `inspect` to confirm availability of dependencies

### Installation Sequence
Follow: Runtime → Glyph → Font → Text → Raster → Print. Avoid last-minute installations by planning the order in advance.

### Submission Protocol
Submit only when all requested outputs (e.g., `print_ready`) are explicitly confirmed. Reuse available outputs like `runtime_ready` to save work units.
