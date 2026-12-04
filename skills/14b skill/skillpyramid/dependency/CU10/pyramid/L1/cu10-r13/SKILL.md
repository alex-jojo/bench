---
name: dependency-cu10-cu10-r13
description: |
  Print Installation Dependency Chain with Prerequisite Verification
---

# Print Installation Dependency Chain with Prerequisite Verification

## Purpose
Install print_ready component after verifying required dependencies through a reusable verification sequence

## When to Use
When installing print_ready and needing to confirm dependencies like runtime, glyph, font, text, and raster components are ready

## Inputs / Expected Context
- available_outputs list containing runtime_ready, glyph_ready, font_ready, text_ready, raster_ready
- Target component: print_ready
- Starting_stock state with required dependencies
- Remaining work units for installation

## Workflow
1. [reuse skill: prerequisite-verification-sequence | when: before installing print_ready | provides: confirmed prerequisite readiness]
2. Execute `install_runtime`, `install_glyph`, `install_font`, `install_text`, and `install_raster` in sequence
3. Verify all components are ready in available_outputs
4. Submit installation when all dependencies are satisfied

## Verification
Confirm prerequisite verification sequence completes successfully and all required components (runtime, glyph, font, text, raster) are present in available_outputs before proceeding with print_ready installation

## Constraints / Guardrails
- Only proceed with installation after successful prerequisite verification
- Maintain strict installation order of dependencies
- Ensure no redundant installations of already-ready components
- Validate work unit availability before sequence execution

## Output
print_ready component installed with all prerequisite dependencies satisfied
