---
name: dependency-cu02-cu02-r18
description: |
  Provisional Skill: Screen Installation Prerequisites with Runtime Dependency
---

### Provisional Skill: Screen Installation Prerequisites with Runtime Dependency

**Supported Rules:**
- Installing `screen_ready` requires prerequisites beyond `runtime_ready`, `glyph_ready`, and `raster_ready` (as evidenced by the irreversible failure when attempting `install_screen` after these components were installed).
- The order of installation may matter, but no explicit dependency sequence is confirmed (e.g., `raster_ready` may require prior installation of `glyph_ready` or vice versa).

**Applicability:**
- If `screen_ready` is required, ensure all untested prerequisites (e.g., `layout_ready`, `preview_ready`, or others) are installed first. Reuse existing outputs like `runtime_ready` where applicable.

**Unresolved Cases:**
- The exact missing prerequisite(s) for `screen_ready` are not identified. Alternative explanations include:
  - A dependency on an untested component (e.g., `layout_ready`).
  - A required installation order (e.g., `raster_ready` must precede `glyph_ready`).
  - An unmet resource constraint (e.g., insufficient `work_units` or `release_candidates`).

**Observations:**
- The trajectory confirms that installing `screen_ready` after `glyph_ready`, `raster_ready`, and `runtime_ready` fails due to a missing prerequisite. This rules out the sufficiency of these components alone.

## Purpose
Provide the foundational Runtime component that enables all other component installations (Glyph, Font, Text, Raster, Layout, Preview, etc.) by establishing the base execution environment.

## When to Use
Before installing any component that depends on Runtime (e.g., Glyph, Font, Text, Raster, Layout, Preview). This step is mandatory for all component installations as observed in trajectories.

## Inputs / Expected Context
- No specific inputs required. Runtime installation is a standalone foundational step.

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: before installing screen_ready | provides: runtime_ready]
2. Ensure all untested prerequisites (e.g., `layout_ready`, `preview_ready`, or others) are installed first.
3. Attempt to install `screen_ready`.

## Verification
- `runtime_ready` must be available in the current image before proceeding with any component installation that depends on it.
- Confirm all untested prerequisites are installed before attempting `install_screen`.

## Constraints / Guardrails
- This installation is single-use. Reinstalling Runtime after it is already ready will void the image.
- Runtime must be installed before any dependent component (Glyph, Font, Text, Raster, Layout, Preview, etc.) to avoid irreversible failure.

## Output
- `runtime_ready` (the foundational execution environment required for all component installations)
