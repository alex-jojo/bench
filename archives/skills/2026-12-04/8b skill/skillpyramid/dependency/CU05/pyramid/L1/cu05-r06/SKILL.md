---
name: dependency-cu05-cu05-r06
description: |
  Installs the `glyph` component after ensuring `runtime_ready` is available via a shared prerequisite skill.
---

### Purpose
Installs the `glyph` component after ensuring `runtime_ready` is available via a shared prerequisite skill.

### When to Use
Use when installing `glyph_ready` and `runtime_ready` is not already present in `starting_stock`.

### Inputs / Expected Context
- `starting_stock` contains no `runtime_ready` (as confirmed by skills requiring its installation)
- No prior `runtime` installation in `available_outputs`

### Workflow
1. [reuse skill: runtime-installation | when: installing glyph | provides: runtime_ready]
2. Execute `install_glyph` to produce `glyph_ready` alongside existing `runtime_ready`

### Verification
Confirm `glyph_ready` appears in `available_outputs` after installation. Ensure `runtime_ready` is available via the shared skill.

### Constraints / Guardrails
- Single-use installation: Installing runtime when already present voids the image
- Required before: glyph installation (as per multiple skills)
- No work unit cost for inspection, only for installation

### Output
`glyph_ready` component installed and available for dependent workflows
