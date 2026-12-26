---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Dependency Installation Order
Install components in the sequence: Runtime → Glyph → Font → Text. This ensures compatibility and avoids conflicts in text processing workflows.

### Pre-Installation Inspection
Always inspect available_outputs before installing any component. Verify which components are already present to avoid redundant or invalid installations.

### Post-Install Verification
After each installation, confirm the produced output is available in available_outputs. Do not proceed to the next step until validation is complete.

### Submission Criteria
Submit only when all requested outputs are confirmed as ready. Avoid premature submission even if most components are installed.

### Prerequisite Examples
- For PDF installation, confirm `layout_ready` and `runtime_ready` are present in available_outputs
- For Print, ensure `layout_ready` and `preview_ready` are available
- For Text, verify `glyph_ready`, `font_ready`, and `runtime_ready` are present

### Installation Workflow
1. Use `inspect` to verify available_outputs and required_output
2. Install components in dependency order (Runtime → Glyph → Font → Text)
3. Check prerequisites with `inspect` before installing any component
4. After each installation, re-inspect to confirm required_output is achieved
5. Submit immediately when all requested outputs are confirmed in available_outputs
