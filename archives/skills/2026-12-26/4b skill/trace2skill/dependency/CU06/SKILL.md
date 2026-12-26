---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Always inspect available_outputs before installing any component to verify prerequisites and required output readiness
2. Check if required outputs are already ready in available_outputs before installation
3. Install components in dependency order: Runtime → Glyph → Font → Screen → Preview
4. Reuse existing outputs (e.g., runtime_ready, glyph_ready) to fulfill required outputs without redundant installations
5. Verify all prerequisites for each component before installation using inspect
6. Submit only when all requested outputs are explicitly confirmed in available_outputs
7. Track progress via available_outputs after each installation to avoid image voiding
8. Avoid installing components not listed in required_output
9. Follow component-specific dependency rules (e.g., Print requires Layout/Runtime)
10. Use inspect to track progress and ensure no unnecessary installations occur


## Learning objective

### Dependency Order
Install components in the order required by their dependencies. For example, install Runtime first, then Glyph, then Font, then Screen to enable Preview, and finally Preview as the final step.

### Verification Steps
After each installation, inspect available_outputs to confirm component readiness. This ensures progress toward the target output and prevents invalid installations.

### Workflow Steps
1. Install Runtime first, then Glyph, then Font, then Screen to enable Preview.
2. Install Preview last as the final step.
3. After each installation, inspect available_outputs to confirm readiness.
4. Only submit when all requested outputs are confirmed as ready.