---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Always inspect available_outputs first to understand current state
2. Verify required_output before installing any components
3. Install only components explicitly needed for required_output
4. Check prerequisites for each installation step
5. Use inspect to track remaining resources and available outputs

### Key Steps
1. Inspect available outputs and required outputs
2. Install only components needed for required outputs
3. Check prerequisites before each installation
4. Avoid unnecessary installations

### Installation Steps
1. Always inspect available_outputs before installing any component
2. Verify prerequisite components are ready (e.g., check for `font_ready` before installing `preview_ready`)
3. Install components in dependency order (e.g., install `font_ready` before `preview_ready`)
4. Confirm target component is in available_outputs before installation
5. Avoid last-minute installations by planning the sequence in advance

### Workflow
1. Inspect to confirm required_output is not already available
2. Install components in order of dependencies (check available_outputs for prerequisites)
3. Avoid installing glyph/raster unless explicitly required by required_output
4. Submit only when all requested outputs are ready

Follow these steps:
1. After each installation, inspect available outputs to confirm the required output is ready.
2. Submit immediately when all requested outputs are achieved.
3. Only install components explicitly required for the task. Avoid unnecessary installations that may cause prerequisites to fail.

### Dependency Order
Install components in an order that satisfies dependencies: 
- Install Layout before Screen
- Install Font before Text
- Install Runtime before Export

### Installation Sequence
- Follow Runtime → Glyph → Font → Text → Layout → PDF order for critical dependencies
- Install components in the order they appear in the required_output's dependency graph
- Only install components explicitly needed for the required_output


## References

### dependency-order.md
This reference file contains proven dependency order patterns for component installations. Use it to plan installation sequences that respect prerequisite relationships.