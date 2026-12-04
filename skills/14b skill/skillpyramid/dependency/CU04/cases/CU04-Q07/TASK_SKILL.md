# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install required outputs `export_ready` and `print_ready` on a workstation with no preloaded components, using minimal calls and work units while avoiding irreversible failures.

## Possible Strategies
Use the shared dependency-chain-installation-process to validate prerequisites, install missing components in optimal order, and submit when both required outputs are achieved. Prioritize inspecting the initial state to confirm no preloaded outputs, then install components sequentially with prerequisite validation.

## Retrieved Lessons
- **dependency-chain-installation-process**: Manages component installation sequences with prerequisite validation, ensuring no irreversible failures by verifying dependencies before installation.
- **dependency-cu04-cu04-r13**: Print component installation requires prerequisite validation through a shared process, which may involve dependencies like `raster_ready`, `export_ready`, or `pdf_ready`.
- **dependency-cu04-cu04-r01**: Export component installation requires sequential validation through a shared process, which may involve dependencies like `runtime_ready`, `glyph_ready`, `font_ready`, etc.

## Execution Checklist
1. **Inspect** the initial state to confirm no preloaded outputs (`export_ready` and `print_ready` are not present).
2. **Install Export component** if not already ready using `install_export`, ensuring prerequisites are validated through the shared dependency process.
3. **Install Print component** if not already ready using `install_print`, ensuring prerequisites (e.g., `export_ready`, `raster_ready`, or `pdf_ready`) are validated through the shared dependency process.
4. **Submit** via `submit_installation` only when both `export_ready` and `print_ready` are explicitly confirmed in `available_outputs`.

## Cautions
- Installing components with unmet prerequisites will permanently void the image.
- Each installation attempt consumes 1 work unit; ensure sufficient resources are available.
- Verify component readiness before installation to avoid redundant calls.
- Submit only when both required outputs (`export_ready` and `print_ready`) are explicitly ready in `available_outputs`.

Current observations and environment feedback always override this skill.