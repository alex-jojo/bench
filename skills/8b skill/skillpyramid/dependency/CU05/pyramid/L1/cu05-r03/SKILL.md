---
name: dependency-cu05-cu05-r03
description: |
  Installs font with required runtime prerequisite for consistent workflow
---

### Purpose
Installs font with required runtime prerequisite for consistent workflow

### When to Use
Use when installing font in workflows requiring `runtime_ready` as a foundational prerequisite.

### Inputs / Expected Context
- `starting_stock` contains no `runtime_ready` (as confirmed by shared part requirements)
- No prior `runtime` installation in `available_outputs`

### Workflow
1. [reuse skill: runtime-installation | when: installing font | provides: runtime_ready]
2. Execute `install_font` to produce `font_ready`
3. Verify `font_ready` is in `available_outputs` after installation

### Verification
Confirm `runtime_ready` and `font_ready` appear in `available_outputs` after installation. Failure to install runtime voids the image (per shared part constraints).

### Constraints / Guardrails
- Single-use installation: Installing runtime when already present voids the image
- Required before: `font` installation
- No work unit cost for inspection, only for installation

### Output
`font_ready` component installed with guaranteed `runtime_ready` prerequisite for dependent workflows
