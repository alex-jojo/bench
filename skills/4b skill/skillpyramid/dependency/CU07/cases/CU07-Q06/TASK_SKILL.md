# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components to meet the required outputs, leveraging existing starting stock components and managing work units efficiently.

## Possible Strategies
1. **Inspect current state** to verify available outputs and prerequisites.
2. **Install missing components** in an order that satisfies dependencies (e.g., install `install_layout` before `install_preview`).
3. **Submit installation** once all required outputs are ready.

## Retrieved Lessons
- **dependency-cu07-cu07-r01**: `install_export` directly produces `export_ready` without requiring additional components.
- **dependency-cu07-cu07-r12**: `install_preview` requires `layout_ready` to be installed first.
- **dependency-cu07-cu07-r04**: Starting stock includes `font_ready`, `glyph_ready`, and `runtime_ready`, which are not required for the target outputs.

## Execution Checklist
1. **Inspect** the current state to confirm available outputs and remaining resources.
2. **Install `install_layout`** if `layout_ready` is not already present (required for `install_preview`).
3. **Install `install_preview`** to produce `preview_ready`.
4. **Install `install_print`** to produce `print_ready`.
5. **Install `install_export`** to produce `export_ready`.
6. **Submit** the work order using `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready.

## Cautions
- Avoid installing components already ready (e.g., `font_ready`, `glyph_ready`) to prevent voiding the image.
- Ensure `layout_ready` is installed before `install_preview` to avoid prerequisite errors.
- Manage work units carefully, as installations consume units and void the image if attempted without sufficient resources.
- Submit only when all requested outputs are confirmed ready, as premature submission may fail.