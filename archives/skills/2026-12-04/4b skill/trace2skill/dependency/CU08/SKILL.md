# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always use `inspect` to verify prerequisites before installing any component. Follow dependency hierarchy: install components in order of their required prerequisites. Only install components explicitly needed for the target output. Check required outputs before installation. Avoid installing unrelated components. Submit immediately when all requested outputs are ready. For PDF installation, ensure `font_ready`, `glyph_ready`, and `runtime_ready` are available. Reinspect after each installation to confirm updated outputs. Use `submit_installation` only when all required outputs are confirmed via `inspect`.

>⚠️ **Do not install final components without verifying all prerequisites via `inspect`.**

[References](#references)


### Preinstallation and Dependency Checks
- Always use `inspect` to verify available_outputs and prerequisites before installing any component
- Check tool descriptions for explicit prerequisite requirements
- Confirm component dependencies through system validation rather than assumptions
- Validate prerequisites: Check that all required components are present in available_outputs before installation
- Follow dependency order: Install components in sequence that satisfies downstream requirements
- Focus on required components: Only install components directly related to the target output
- Reuse already installed components from starting_stock and previous installations to minimize calls


### Installation Order
Install components in this sequence: Runtime → Glyph → Font → Text → Layout → Raster → PDF. This order ensures prerequisite components are available for subsequent installations.

### Post-Installation Verification
After each installation, inspect available_outputs to confirm the component is ready and no prerequisites are missing.

### Submission Rules
- Do not submit until all requested outputs are confirmed ready
- Verify each output's status through inspection
- Use "submit_installation" only after successful validation

## References
- [prerequisite-checks.md](references/prerequisite-checks.md): Detailed dependency requirements for each component.


## File references/prerequisite-checks.md

---
name: prerequisite-checks
description: Detailed dependency requirements for each component
---

### Component Dependencies
- `install_pdf` requires: `font_ready`, `glyph_ready`, `runtime_ready`
- `install_layout` requires: `text_ready`, `font_ready`
- `install_raster` requires: `preview_ready`, `runtime_ready`

### Verification Steps
1. Always use `inspect` before installation
2. Check for all required outputs in `available_outputs`
3. If missing, install prerequisites first
4. Reinspect after each installation

