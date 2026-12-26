---
name: runtime-installation
description: |
  Installs the runtime component to produce runtime_ready, a prerequisite for multiple workflows
---

### Purpose
Installs the `runtime` component to produce `runtime_ready`, a foundational prerequisite for components like export, layout, glyph, pdf, print, raster, screen, and text.

### When to Use
Use when installing components that explicitly require `runtime_ready` as a prerequisite (e.g., export, layout, glyph, pdf, print, raster, screen, text).

### Inputs / Expected Context
- `starting_stock` contains no `runtime_ready` (as confirmed by skills requiring its installation)
- No prior `runtime` installation in `available_outputs`

### Workflow
1. [reuse skill: runtime-installation | when: runtime prerequisite | provides: runtime_ready]
2. Execute `install_runtime` to produce `runtime_ready`
3. Verify `runtime_ready` is in `available_outputs` before proceeding to dependent components

### Verification
Confirm `runtime_ready` appears in `available_outputs` after installation. Failure to install runtime voids the image (per skill r05 evidence).

### Constraints / Guardrails
- Single-use installation: Installing runtime when already present voids the image
- Required before: glyph, export, layout, pdf, print, raster, screen, text (as per multiple skills)
- No work unit cost for inspection, only for installation

### Output
`runtime_ready` component installed and available for dependent workflows
