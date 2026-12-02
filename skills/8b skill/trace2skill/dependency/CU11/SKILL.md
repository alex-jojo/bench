---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Key Workflows
1. **Dependency Installation Order**: Install components in this sequence: Runtime → Glyph → Font → Text → Layout → PDF → Screen to ensure all prerequisites are met before final components.
2. **Resource Management**: Use one work unit per installation to preserve units for submission. Check remaining work units before each action.
3. **Progressive Verification**: After every installation, inspect `available_outputs` to confirm readiness. Only proceed when dependencies are satisfied.
4. **Target-Centric Submission**: Submit only when all requested outputs (e.g., `preview_ready`, `print_ready`) are explicitly present in `available_outputs`.

## Validation Checkpoints
- Always inspect `available_outputs` before installation
- Verify prerequisite components are ready before installing dependent components
- Confirm all requested outputs are present before submitting

## Installation Checklist
1. Check `starting_stock` and `available_outputs` for initial components.
2. Identify dependencies for the required output (e.g., `preview_ready` needs `layout_ready`).
3. Install only missing components in dependency order using `install_*` tools.
4. Inspect `available_outputs` after each installation to validate progress.
5. Submit when all requested outputs are ready.
