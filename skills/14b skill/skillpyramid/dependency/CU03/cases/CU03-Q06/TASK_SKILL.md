# Multi-Component Installation with Runtime Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components on a workstation where Font, Glyph, and Runtime are already present, ensuring no unmet dependencies void the image.

## Possible Strategies
Follow a dependency-ordered sequence leveraging existing components:
1. Inspect to confirm current state
2. Install Export (requires runtime_ready)
3. Install Preview (requires runtime_ready and possibly other unlisted dependencies)
4. Install Print (requires runtime_ready and potentially other components)
5. Submit when all required outputs are confirmed

## Retrieved Lessons
- **sequential-component-installation-with-runtime-prerequisites**: Ensures components are installed in order with runtime as the base.
- **component-installation-prerequisite-sequence**: Highlights the need to validate dependencies before installation.
- **dependency-cu03-cu03-r14**: Warns against installing non-target components and emphasizes prerequisite validation.

## Execution Checklist
1. **Inspect** to verify current `available_outputs` contains `font_ready`, `glyph_ready`, and `runtime_ready` from starting_stock.
2. **Install Export** using `install_export` if `export_ready` is not present. Confirm readiness via inspection after installation.
3. **Install Preview** using `install_preview` if `preview_ready` is not present. Note: Preview may have unlisted prerequisites (e.g., Layout) not present in starting_stock.
4. **Install Print** using `install_print` if `print_ready` is not present. Ensure no unmet dependencies exist based on inspection.
5. **Submit** using `submit_installation` only when `export_ready`, `preview_ready`, and `print_ready` are all confirmed in `available_outputs`.

## Cautions
- Avoid installing components with unmet prerequisites (e.g., Preview may require Layout, which is not in starting_stock).
- Always inspect after each installation to confirm readiness and avoid voiding the image.
- Do not install components unrelated to the target output (e.g., PDF or Raster) as they may introduce untested dependencies.
- If any installation fails or voids the image, stop immediately and reassess dependencies.

Current observations and environment feedback always override this skill.