---
name: dependency-cu11-cu11-r16
description: |
  Raster Installation with Runtime Prerequisite
---

### Purpose
Install raster_ready by sequentially installing required components after ensuring runtime readiness.

### When to Use
When raster_ready is the target output and runtime_ready is available from install-runtime.

### Inputs / Expected Context
- `runtime_ready` must be present in available_outputs.
- No conflicting prerequisites for font, glyph, text, or layout components.

### Workflow
1. [reuse skill: install-runtime | when: runtime prerequisite | provides: runtime_ready]
2. Install `glyph_ready` using `install_glyph` tool.
3. Install `font_ready` using `install_font` tool.
4. Install `text_ready` using `install_text` tool.
5. Install `layout_ready` using `install_layout` tool.
6. Install `raster_ready` using `install_raster` tool.
7. Confirm `raster_ready` is added to `available_outputs` via inspection.

### Verification
Check that `raster_ready` appears in `available_outputs` after installation. Ensure runtime_ready was properly installed before proceeding.

### Constraints / Guardrails
- **Single-Use:** Installing runtime_ready when already present or with missing prerequisites voids the image.
- **Prerequisite Enforcement:** Must install runtime_ready before font, glyph, or layout components to avoid failures.
- **No Overlap:** Strictly follows the observed sequence for raster_ready installation while delegating runtime readiness to install-runtime.

### Output
`raster_ready` is produced, fulfilling the target output requirement.
