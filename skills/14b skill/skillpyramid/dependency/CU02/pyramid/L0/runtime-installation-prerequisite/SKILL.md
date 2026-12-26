---
name: runtime-installation-prerequisite
description: |
  Install the foundational Runtime component required for all subsequent component installations.
---

# Runtime Installation Prerequisite

## Purpose
Provide the foundational Runtime component that enables all other component installations (Glyph, Font, Text, Raster, Layout, Preview, etc.) by establishing the base execution environment.

## When to Use
Before installing any component that depends on Runtime (e.g., Glyph, Font, Text, Raster, Layout, Preview). This step is mandatory for all component installations as observed in trajectories.

## Inputs / Expected Context
- No specific inputs required. Runtime installation is a standalone foundational step.

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: foundational runtime setup | provides: runtime_ready]
2. Execute `install_runtime` to produce `runtime_ready`.
3. Confirm `runtime_ready` is available via inspection.

## Verification
- `runtime_ready` must be available in the current image before proceeding with any component installation that depends on it.

## Constraints / Guardrails
- This installation is single-use. Reinstalling Runtime after it is already ready will void the image.
- Runtime must be installed before any dependent component (Glyph, Font, Text, Raster, Layout, Preview, etc.) to avoid irreversible failure.

## Output
- `runtime_ready` (the foundational execution environment required for all component installations)
