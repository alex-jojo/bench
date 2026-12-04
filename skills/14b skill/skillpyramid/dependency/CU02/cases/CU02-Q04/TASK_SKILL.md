# Print Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (`print_ready`) by verifying and fulfilling its prerequisites using minimal calls.

## Possible Strategies
Verify existing stock for required prerequisites, install missing components in dependency order, then submit when `print_ready` is achieved.

## Retrieved Lessons
- **dependency-cu02-cu02-r14**: Print installation requires checking existing stock for prerequisites (e.g., `layout_ready`, `font_ready`, `text_ready`).
- **dependency-cu02-cu02-r13**: Core prerequisites include `runtime_ready`, `glyph_ready`, and sequential installation of `font`, `text`, and `layout`.
- **dependency-cu02-cu02-r10**: Work units and resource checks are critical to avoid voiding the image during installation.

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm `glyph_ready`, `raster_ready`, and `runtime_ready` are present (as per `starting_stock`).
2. **Install missing prerequisites**:
   - `install_font` → produces `font_ready` (requires `glyph_ready` already present)
   - `install_text` → produces `text_ready` (requires `font_ready`)
   - `install_layout` → produces `layout_ready` (requires `text_ready`)
3. **Install Print**:
   - `install_print` → produces `print_ready` (requires `layout_ready`, `raster_ready`, `runtime_ready`)
4. **Submit** when `print_ready` is confirmed in `available_outputs`.

## Cautions
- Installing components with missing prerequisites (e.g., `layout_ready` for `print_ready`) will void the image.
- Reinstalling already-ready components (e.g., `glyph_ready`) will void the image.
- Always verify dependencies via `inspect` before installation to avoid invalid actions.

Current observations and environment feedback always override this skill.