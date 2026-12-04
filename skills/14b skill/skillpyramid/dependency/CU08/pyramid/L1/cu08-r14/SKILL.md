---
name: print-installation-prerequisite-check
description: |
  Provisional Skill: Print Installation Dependency Check using shared prerequisite validation
---

# Print Installation Prerequisite Check

## Purpose
Identify and resolve unresolved prerequisites for `print_ready` installation using standardized prerequisite validation and sequential dependency management.

## When to Use
When installing `print_ready` and encountering failures due to unmet dependencies beyond the explicitly listed components (runtime, glyph, font, text, screen).

## Inputs / Expected Context
- Starting image with known `starting_stock` outputs (e.g., `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `screen_ready`)
- Observed failure during `install_print` indicating missing prerequisites
- Available tools for inspecting and installing components

## Workflow
[reuse skill: prerequisite-validation-sequential-dependency-management | when: installing print_ready | provides: prerequisite validation and dependency management]
1. Use shared prerequisite validation process to inspect current image state
2. Identify unresolved dependencies not covered by explicitly listed components
3. Test potential untested prerequisites (e.g., `layout_ready`, `raster_ready`, `export_ready`)
4. Resolve identified missing dependencies through sequential installation

## Verification
- Confirm prerequisite validation process correctly identifies missing components
- Verify resolved dependencies allow successful `install_print` execution
- Ensure no image voiding occurs during dependency resolution

## Constraints / Guardrails
- Must use shared prerequisite validation process for all dependency checks
- Cannot assume dependencies beyond explicitly listed components without verification
- Must test alternative sequences if initial installation order fails

## Output
Identification of unresolved prerequisite(s) for `print_ready` installation and resolution through sequential dependency management
